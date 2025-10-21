import json
import base64
from channels.generic.websocket import AsyncWebsocketConsumer
import asyncio
from channels.db import database_sync_to_async
from employer_app.models import InterviewCandidate

# Track connected roles per session in-memory. This avoids expiring the link
# until both the interviewer and candidate have connected at least once.
# Key: session_id (token), Value: set of roles {"Interviewer", "Candidate"}
_session_connected_roles = {}

# Track screen sharing state per session
# Key: session_id (token), Value: {"locked": bool, "holder": str, "pending_requests": list}
_screen_share_state = {}


class InterviewConsumer(AsyncWebsocketConsumer):
    
    
    @database_sync_to_async
    def mark_session_expired(self, session_id):
        """Mark the interview session as expired in the database"""
        try:
            candidate = InterviewCandidate.objects.get(token=session_id)
            candidate.session_expired = True
            candidate.save()
            print(f"🔒 Session {session_id} marked as expired in database")
            return True
        except InterviewCandidate.DoesNotExist:
            print(f"❌ Candidate with token {session_id} not found")
            return False

    @database_sync_to_async
    def is_session_expired(self, session_id):
        try:
            candidate = InterviewCandidate.objects.get(token=session_id)
            return bool(candidate.session_expired)
        except InterviewCandidate.DoesNotExist:
            return False

    async def handle_screen_share_request(self):
        """Handle screen share request with proper locking logic"""
        # Get or create screen share state for this session
        if self.session_id not in _screen_share_state:
            _screen_share_state[self.session_id] = {
                "locked": False,
                "holder": None,
                "pending_requests": []
            }
        
        state = _screen_share_state[self.session_id]
        
        # If no one is sharing, grant the request
        if not state["locked"]:
            state["locked"] = True
            state["holder"] = self.user_type
            
            # Send lock notification
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'screen_share_lock',
                    'sender': self.user_type,
                    'active': True,
                    'holder': self.user_type,
                    'session_id': self.session_id
                }
            )
            
            # Grant the request
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'screen_share_granted',
                    'sender': self.user_type,
                    'session_id': self.session_id
                }
            )
        else:
            # Someone is already sharing, deny the request
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'screen_share_denied',
                    'sender': self.user_type,
                    'holder': state["holder"],
                    'session_id': self.session_id
                }
            )

    async def handle_screen_share_release(self):
        """Handle screen share release"""
        if self.session_id in _screen_share_state:
            _screen_share_state[self.session_id]["locked"] = False
            _screen_share_state[self.session_id]["holder"] = None
            
            # Send lock release notification
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'screen_share_lock',
                    'sender': self.user_type,
                    'active': False,
                    'holder': None,
                    'session_id': self.session_id
                }
            )
    async def connect(self):
        try:
            print(f"🔌 WebSocket connection attempt - URL: {self.scope['path']}")
            print(f"🔌 URL route kwargs: {self.scope.get('url_route', {}).get('kwargs', {})}")
            print(f"🔌 Headers: {dict(self.scope.get('headers', []))}")
            
            # Extract session_id and user_type from URL parameters
            url_kwargs = self.scope.get('url_route', {}).get('kwargs', {})
            self.session_id = url_kwargs.get('session_id')
            self.user_type = url_kwargs.get('user_type')
            
            if not self.session_id or not self.user_type:
                print(f"❌ Missing required parameters: session_id={self.session_id}, user_type={self.user_type}")
                await self.close(code=4000)
                return
                
            self.room_group_name = f'interview_{self.session_id}'

            print(f"🔌 Parsed session_id: {self.session_id}, user_type: {self.user_type}")

            # Join room group
            await self.channel_layer.group_add(
                self.room_group_name,
                self.channel_name
            )

            await self.accept()
            print(f"✅ WebSocket accepted for {self.user_type} in session {self.session_id}")

            # Application-level heartbeat to keep proxies from closing idle sockets
            self._heartbeat_running = True
            self._heartbeat_task = asyncio.create_task(self._server_heartbeat())

            # If session already expired, inform the client and keep connection minimal
            try:
                already_expired = await self.is_session_expired(self.session_id)
                print(f"🔍 Session expired check: {already_expired}")
            except Exception as e:
                print(f"⚠️ Session expired check failed: {e}")
                already_expired = False
                
            if already_expired:
                # Notify the client so UI can show proper template/overlay
                await self.send(text_data=json.dumps({
                    'type': 'session_expired',
                    'session_id': self.session_id
                }))
                print(f"📤 Sent session expired message to {self.user_type}")
                # Do not close here to avoid abrupt UX; client pages already block at HTTP route

            # Send user joined message
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'user_joined',
                    'user': self.user_type,
                    'session_id': self.session_id
                }
            )
            
            print(f"✅ WebSocket connected: {self.user_type} for session {self.session_id}")

            # Track connected roles for this session
            roles = _session_connected_roles.get(self.session_id)
            if roles is None:
                roles = set()
                _session_connected_roles[self.session_id] = roles
            roles.add('Interviewer' if str(self.user_type).lower() == 'interviewer' else 'Candidate')

            print(f"👥 Connected roles for session {self.session_id}: {roles}")

            # If both roles have connected at least once, mark the DB session as expired.
            if 'Interviewer' in roles and 'Candidate' in roles:
                await self.mark_session_expired(self.session_id)
                print(f"🔒 Session {self.session_id} marked as expired - both roles connected")
            
        except Exception as e:
            print(f"❌ WebSocket connection error: {e}")
            print(f"❌ Error type: {type(e).__name__}")
            import traceback
            print(f"❌ Traceback: {traceback.format_exc()}")
            
            # Try to send an error message before closing
            try:
                await self.send(text_data=json.dumps({
                    'type': 'connection_error',
                    'error': str(e),
                    'session_id': getattr(self, 'session_id', 'unknown')
                }))
            except:
                pass
                
            await self.close()

    async def disconnect(self, close_code):
        try:
            # Leave room group
            await self.channel_layer.group_discard(
                self.room_group_name,
                self.channel_name
            )

            # Send user left message
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'user_left',
                    'user': self.user_type,
                    'session_id': self.session_id
                }
            )
            
            # Stop heartbeat
            try:
                self._heartbeat_running = False
                if hasattr(self, '_heartbeat_task') and self._heartbeat_task:
                    self._heartbeat_task.cancel()
            except Exception:
                pass

            print(f"🔌 WebSocket disconnected: {self.user_type} from session {self.session_id}, close_code: {close_code}")
            # Update in-memory role tracking
            try:
                roles = _session_connected_roles.get(self.session_id)
                if roles:
                    role_label = 'Interviewer' if str(self.user_type).lower() == 'interviewer' else 'Candidate'
                    roles.discard(role_label)
                    # Clean up empty sets to avoid memory growth
                    if not roles:
                        _session_connected_roles.pop(self.session_id, None)
            except Exception:
                pass
            
            # Clean up screen share state if the holder disconnects
            try:
                if self.session_id in _screen_share_state:
                    state = _screen_share_state[self.session_id]
                    if state["holder"] == self.user_type:
                        state["locked"] = False
                        state["holder"] = None
            except Exception:
                pass
            
        except Exception as e:
            print(f"❌ WebSocket disconnect error: {e}")

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
            message_type = data.get('type')

            # Heartbeat from client
            if str(message_type).lower() in ("ping", "client_ping", "heartbeat"):
                await self.send(text_data=json.dumps({"type": "pong", "ts": data.get("ts")}))
                return

            if message_type == 'chat':
                # Handle chat messages
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'chat_message',
                        'sender': self.user_type,
                        'message': data.get('message', ''),
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'video_offer':
                # Handle WebRTC video offer
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'video_offer',
                        'sender': self.user_type,
                        'offer': data.get('offer'),
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'video_answer':
                # Handle WebRTC video answer
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'video_answer',
                        'sender': self.user_type,
                        'answer': data.get('answer'),
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'ice_candidate':
                # Handle WebRTC ICE candidates
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'ice_candidate',
                        'sender': self.user_type,
                        'candidate': data.get('candidate'),
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'screen_share':
                # Handle screen sharing
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'screen_share',
                        'sender': self.user_type,
                        'image': data.get('image'),
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'screen_share_request':
                # Handle screen share request with logic
                await self.handle_screen_share_request()

            elif message_type == 'screen_share_grant':
                # Handle screen share grant
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'screen_share_granted',
                        'sender': self.user_type,
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'screen_share_deny':
                # Handle screen share deny
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'screen_share_denied',
                        'sender': self.user_type,
                        'holder': data.get('holder'),
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'screen_share_lock':
                # Handle screen share lock
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'screen_share_lock',
                        'sender': self.user_type,
                        'active': data.get('active'),
                        'holder': data.get('holder'),
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'screen_share_release':
                # Handle screen share release
                await self.handle_screen_share_release()

            elif message_type == 'media_state':
                # Handle mic/camera state updates
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'media_state',
                        'sender': self.user_type,
                        'media': data.get('media'),
                        'enabled': data.get('enabled'),
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'end_interview':
                # Handle interview end
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'end_interview',
                        'sender': self.user_type,
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'proxy_violation':
                # Handle proxy violation notifications
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'proxy_violation',
                        'sender': self.user_type,
                        'violation_type': data.get('violation_type'),
                        'violation_count': data.get('violation_count'),
                        'violation_limit': data.get('violation_limit'),
                        'session_id': self.session_id
                    }
                )

            elif message_type == 'interview_terminated_violations':
                # Handle interview termination due to violations
                await self.channel_layer.group_send(
                    self.room_group_name,
                    {
                        'type': 'interview_terminated_violations',
                        'sender': self.user_type,
                        'violation_count': data.get('violation_count'),
                        'violation_limit': data.get('violation_limit'),
                        'reason': data.get('reason'),
                        'session_id': self.session_id
                    }
                )


        except json.JSONDecodeError as e:
            print(f"❌ JSON decode error: {e}")
        except Exception as e:
            print(f"❌ Error processing message: {e}")

    async def _server_heartbeat(self):
        """Periodically send ping to client to keep connection alive across proxies."""
        try:
            while getattr(self, '_heartbeat_running', False):
                try:
                    await self.send(text_data=json.dumps({"type": "server_ping"}))
                except Exception as e:
                    print(f"⚠️ Heartbeat send failed: {e}")
                await asyncio.sleep(20)
        except asyncio.CancelledError:
            return

    async def chat_message(self, event):
        # Send chat message to WebSocket
        try:
            await self.send(text_data=json.dumps({
                'type': 'chat',
                'sender': event['sender'],
                'message': event['message'],
                'session_id': event['session_id']
            }))
            print(f"💬 Chat message sent from {event['sender']} in session {event['session_id']}")
        except Exception as e:
            print(f"❌ Error sending chat message: {e}")

    async def video_offer(self, event):
        # Send video offer to other participants
        if event['sender'] != self.user_type:
            await self.send(text_data=json.dumps({
                'type': 'video_offer',
                'sender': event['sender'],
                'offer': event['offer'],
                'session_id': event['session_id']
            }))

    async def video_answer(self, event):
        # Send video answer to other participants
        if event['sender'] != self.user_type:
            await self.send(text_data=json.dumps({
                'type': 'video_answer',
                'sender': event['sender'],
                'answer': event['answer'],
                'session_id': event['session_id']
            }))

    async def ice_candidate(self, event):
        # Send ICE candidate to other participants
        if event['sender'] != self.user_type:
            await self.send(text_data=json.dumps({
                'type': 'ice_candidate',
                'sender': event['sender'],
                'candidate': event['candidate'],
                'session_id': event['session_id']
            }))

    async def screen_share(self, event):
        # Send screen share to other participants
        if event['sender'] != self.user_type:
            await self.send(text_data=json.dumps({
                'type': 'screen_share',
                'sender': event['sender'],
                'image': event['image'],
                'session_id': event['session_id']
            }))

    async def media_state(self, event):
        # Relay mic/camera state to other participants (not sender)
        if event['sender'] != self.user_type:
            await self.send(text_data=json.dumps({
                'type': 'media_state',
                'sender': event['sender'],
                'media': event['media'],
                'enabled': event['enabled'],
                'session_id': event['session_id']
            }))

    async def end_interview(self, event):
        # Send interview end notification to all participants
        await self.send(text_data=json.dumps({
            'type': 'end_interview',
            'sender': event['sender'],
            'session_id': event['session_id']
        }))

    async def screen_share_request(self, event):
        # Handle screen share request
        await self.send(text_data=json.dumps({
            'type': 'screen_share_request',
            'sender': event['sender'],
            'session_id': event['session_id']
        }))

    async def screen_share_granted(self, event):
        # Handle screen share granted
        await self.send(text_data=json.dumps({
            'type': 'screen_share_granted',
            'sender': event['sender'],
            'session_id': event['session_id']
        }))

    async def screen_share_denied(self, event):
        # Handle screen share denied
        await self.send(text_data=json.dumps({
            'type': 'screen_share_denied',
            'sender': event['sender'],
            'holder': event.get('holder'),
            'session_id': event['session_id']
        }))

    async def screen_share_lock(self, event):
        # Handle screen share lock
        await self.send(text_data=json.dumps({
            'type': 'screen_share_lock',
            'sender': event['sender'],
            'active': event.get('active'),
            'holder': event.get('holder'),
            'session_id': event['session_id']
        }))

    async def user_joined(self, event):
        # Send user joined notification
        # Notify only the opposite party (avoid echoing back to the joiner)
        try:
            if str(event['user']).lower() == str(self.user_type).lower():
                return
            await self.send(text_data=json.dumps({
                'type': 'user_joined',
                'user': event['user'],
                'session_id': event['session_id']
            }))
        except Exception as e:
            print(f"❌ Error sending user_joined: {e}")
        # Do not expire on single join. Expire only when both roles have connected
        # (handled in connect() after tracking roles).

    async def user_left(self, event):
        # Send user left notification
        await self.send(text_data=json.dumps({
            'type': 'user_left',
            'user': event['user'],
            'session_id': event['session_id']
        }))

    async def proxy_violation(self, event):
        # Send proxy violation notification to all participants
        await self.send(text_data=json.dumps({
            'type': 'proxy_violation',
            'sender': event['sender'],
            'violation_type': event['violation_type'],
            'violation_count': event['violation_count'],
            'violation_limit': event['violation_limit'],
            'session_id': event['session_id']
        }))

    async def interview_terminated_violations(self, event):
        # Send interview termination notification to all participants
        await self.send(text_data=json.dumps({
            'type': 'interview_terminated_violations',
            'sender': event['sender'],
            'violation_count': event['violation_count'],
            'violation_limit': event['violation_limit'],
            'reason': event['reason'],
            'session_id': event['session_id']
        }))

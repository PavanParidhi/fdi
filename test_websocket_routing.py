#!/usr/bin/env python
"""
Test script to verify WebSocket routing is working correctly
"""
import asyncio
import websockets
import json
import sys

async def test_websocket_connection():
    """Test WebSocket connection to the interview endpoint"""
    try:
        # Test URL - replace with your actual server URL
        uri = "ws://localhost:8000/ws/interview/test-session-123/interviewer/"
        print(f"🔌 Testing WebSocket connection to: {uri}")
        
        async with websockets.connect(uri) as websocket:
            print("✅ WebSocket connection successful!")
            
            # Send a test message
            test_message = {
                "type": "test",
                "message": "Hello from test client"
            }
            await websocket.send(json.dumps(test_message))
            print("📤 Test message sent")
            
            # Wait for response
            response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
            print(f"📩 Received response: {response}")
            
    except websockets.exceptions.ConnectionRefused:
        print("❌ Connection refused - server might not be running")
    except websockets.exceptions.InvalidStatusCode as e:
        print(f"❌ Invalid status code: {e.status_code}")
    except asyncio.TimeoutError:
        print("❌ Connection timeout")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("🧪 Testing WebSocket routing...")
    asyncio.run(test_websocket_connection())

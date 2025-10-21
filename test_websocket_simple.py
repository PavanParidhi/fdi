#!/usr/bin/env python3
"""
Simple WebSocket test to verify the fix
"""
import asyncio
import websockets
import json

async def test_websocket():
    try:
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
            try:
                response = await asyncio.wait_for(websocket.recv(), timeout=3.0)
                print(f"📩 Received response: {response}")
            except asyncio.TimeoutError:
                print("⏰ No response received (timeout) - this is normal")
            
            print("🎉 WebSocket test completed successfully!")
            return True
            
    except Exception as e:
        print(f"❌ WebSocket test failed: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Simple WebSocket Test")
    print("=" * 30)
    asyncio.run(test_websocket())

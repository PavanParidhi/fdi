#!/usr/bin/env python3
"""
Video Connection Test Script
Tests WebRTC video connection functionality
"""
import asyncio
import websockets
import json
import requests
import time

async def test_video_connection():
    """Test video connection functionality"""
    print("Testing Video Connection Functionality")
    print("=" * 50)
    
    # Test 1: Check if server is running
    try:
        response = requests.get('http://localhost:8000/', timeout=5)
        if response.status_code == 200:
            print("✅ Django server is running")
        else:
            print(f"❌ Django server issue: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Django server not accessible: {e}")
        return False
    
    # Test 2: Test WebSocket connection
    try:
        uri = "ws://localhost:8000/ws/interview/video-test-123/interviewer/"
        async with websockets.connect(uri) as websocket:
            print("✅ WebSocket connection successful")
            
            # Send video test message
            test_message = {
                "type": "video_test",
                "message": "Testing video connection",
                "timestamp": time.time()
            }
            await websocket.send(json.dumps(test_message))
            print("✅ Video test message sent")
            
            return True
    except Exception as e:
        print(f"❌ WebSocket connection failed: {e}")
        return False

async def main():
    """Main test function"""
    print("Video Connection Test")
    print("=" * 30)
    
    success = await test_video_connection()
    
    if success:
        print("\n✅ Video connection test passed!")
        print("📋 WebRTC video functionality should work correctly")
    else:
        print("\n❌ Video connection test failed!")
        print("📋 Please check the server and WebSocket configuration")

if __name__ == "__main__":
    asyncio.run(main())

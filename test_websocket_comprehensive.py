#!/usr/bin/env python3
"""
Comprehensive WebSocket Test Script for FaceDInterview
Tests both direct connection and through nginx proxy
"""
import asyncio
import websockets
import ssl
import json
import requests
import sys
import time
import os

async def test_direct_websocket():
    """Test direct WebSocket connection to Django server"""
    print("🧪 Testing Direct WebSocket Connection")
    print("=" * 50)
    
    try:
        uri = "ws://localhost:8000/ws/interview/test-session-123/interviewer/"
        print(f"🔌 Connecting to: {uri}")
        
        async with websockets.connect(uri) as websocket:
            print("✅ Direct WebSocket connection successful!")
            
            # Send a test message
            test_message = {
                "type": "test",
                "message": "Hello from test client",
                "user": "interviewer"
            }
            await websocket.send(json.dumps(test_message))
            print("📤 Test message sent")
            
            # Wait for response
            try:
                response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                print(f"📩 Received response: {response}")
                return True
            except asyncio.TimeoutError:
                print("⏰ No response received (timeout)")
                return True  # Connection successful even without response
                
    except OSError as e:
        print(f"❌ Connection error: {e}")
        return False
    except websockets.exceptions.InvalidStatusCode as e:
        print(f"❌ Invalid status code: {e.status_code}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

async def test_nginx_websocket():
    """Test WebSocket connection through nginx proxy"""
    print("\n🧪 Testing WebSocket Connection through Nginx")
    print("=" * 50)
    
    try:
        # Try HTTPS first (WSS)
        host = os.getenv('NGINX_HOST', 'facedinterview.com')
        uri = f"wss://{host}/ws/interview/test-session-456/candidate/"
        print(f"🔌 Connecting to: {uri}")

        # Allow self-signed certificates for testing
        insecure_ctx = ssl.create_default_context()
        insecure_ctx.check_hostname = False
        insecure_ctx.verify_mode = ssl.CERT_NONE

        async with websockets.connect(uri, ssl=insecure_ctx) as websocket:
            print("✅ Nginx WebSocket connection successful!")
            
            # Send a test message
            test_message = {
                "type": "test",
                "message": "Hello from nginx test client",
                "user": "candidate"
            }
            await websocket.send(json.dumps(test_message))
            print("📤 Test message sent")
            
            # Wait for response
            try:
                response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                print(f"📩 Received response: {response}")
                return True
            except asyncio.TimeoutError:
                print("⏰ No response received (timeout)")
                return True  # Connection successful even without response
                
    except websockets.exceptions.InvalidURI as e:
        print(f"❌ Invalid URI: {e}")
        print("   This usually means nginx is redirecting HTTP to HTTPS")
        return False
    except websockets.exceptions.InvalidStatusCode as e:
        print(f"❌ Invalid status code: {e.status_code}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_http_endpoints():
    """Test HTTP endpoints"""
    print("\n🧪 Testing HTTP Endpoints")
    print("=" * 50)
    
    # Test local server
    try:
        response = requests.get('http://localhost:8000/ws-health/', timeout=5)
        if response.status_code == 200:
            print("✅ Local WebSocket health check: OK")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Local WebSocket health check failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Local health check error: {e}")
    
    # Test nginx proxy
    try:
        host = os.getenv('NGINX_HOST', 'facedinterview.com')
        response = requests.get(f'https://{host}/ws-health/', timeout=5, verify=False)
        if response.status_code == 200:
            print("✅ Nginx WebSocket health check: OK")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Nginx WebSocket health check failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Nginx health check error: {e}")

def check_server_status():
    """Check if servers are running"""
    print("\n🔍 Checking Server Status")
    print("=" * 50)
    
    # Check Django server
    try:
        response = requests.get('http://localhost:8000/', timeout=5)
        if response.status_code == 200:
            print("✅ Django server running on port 8000")
        else:
            print(f"⚠️ Django server responding with status: {response.status_code}")
    except Exception as e:
        print(f"❌ Django server not accessible: {e}")
    
    # Check nginx
    try:
        host = os.getenv('NGINX_HOST', 'facedinterview.com')
        response = requests.get(f'https://{host}/', timeout=5, verify=False)
        if response.status_code == 200:
            print("✅ Nginx server running and accessible")
        else:
            print(f"⚠️ Nginx server responding with status: {response.status_code}")
    except Exception as e:
        print(f"❌ Nginx server not accessible: {e}")

async def main():
    """Run all tests"""
    print("🚀 FaceDInterview WebSocket Comprehensive Test")
    print("=" * 60)
    
    # Check server status
    check_server_status()
    
    # Test HTTP endpoints
    test_http_endpoints()
    
    # Test WebSocket connections
    direct_success = await test_direct_websocket()
    nginx_success = await test_nginx_websocket()
    
    # Summary
    print("\n📊 Test Summary")
    print("=" * 50)
    print(f"Direct WebSocket: {'✅ PASS' if direct_success else '❌ FAIL'}")
    print(f"Nginx WebSocket:  {'✅ PASS' if nginx_success else '❌ FAIL'}")
    
    if direct_success and nginx_success:
        print("\n🎉 All tests passed! WebSocket is working correctly.")
    elif direct_success:
        print("\n⚠️ Direct connection works, but nginx proxy has issues.")
        print("   Check nginx configuration for WebSocket support.")
    else:
        print("\n❌ WebSocket connection failed. Check Django server and configuration.")

if __name__ == "__main__":
    asyncio.run(main())

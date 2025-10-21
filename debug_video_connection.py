#!/usr/bin/env python3
"""
Video Connection Debug Script
Helps identify and fix video connection issues in live interview
"""
import asyncio
import websockets
import json
import requests
import time

class VideoConnectionDebugger:
    def __init__(self):
        self.base_url = "http://localhost:8000"
        self.test_token = "debug-video-test-123"
        
    def check_server_status(self):
        """Check if Django server is running"""
        print("🌐 Checking Django Server Status")
        print("=" * 40)
        
        try:
            response = requests.get(f"{self.base_url}/", timeout=5)
            if response.status_code == 200:
                print("✅ Django server is running")
                return True
            else:
                print(f"❌ Django server issue: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Django server not accessible: {e}")
            return False
    
    def check_websocket_health(self):
        """Check WebSocket health"""
        print("\n🔌 Checking WebSocket Health")
        print("=" * 40)
        
        try:
            response = requests.get(f"{self.base_url}/ws-health/", timeout=5)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ WebSocket health: {data['status']}")
                print(f"   Message: {data['message']}")
                return True
            else:
                print(f"❌ WebSocket health check failed: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ WebSocket health error: {e}")
            return False
    
    async def test_websocket_connections(self):
        """Test WebSocket connections for both roles"""
        print("\n🧪 Testing WebSocket Connections")
        print("=" * 40)
        
        results = {}
        
        # Test interviewer connection
        try:
            uri = f"ws://localhost:8000/ws/interview/{self.test_token}/interviewer/"
            async with websockets.connect(uri) as websocket:
                test_message = {
                    "type": "video_debug_test",
                    "message": "Testing interviewer video connection",
                    "role": "interviewer",
                    "timestamp": time.time()
                }
                await websocket.send(json.dumps(test_message))
                results['interviewer'] = True
                print("✅ Interviewer WebSocket: OK")
        except Exception as e:
            results['interviewer'] = False
            print(f"❌ Interviewer WebSocket: {e}")
        
        # Test candidate connection
        try:
            uri = f"ws://localhost:8000/ws/interview/{self.test_token}/candidate/"
            async with websockets.connect(uri) as websocket:
                test_message = {
                    "type": "video_debug_test",
                    "message": "Testing candidate video connection",
                    "role": "candidate",
                    "timestamp": time.time()
                }
                await websocket.send(json.dumps(test_message))
                results['candidate'] = True
                print("✅ Candidate WebSocket: OK")
        except Exception as e:
            results['candidate'] = False
            print(f"❌ Candidate WebSocket: {e}")
        
        return results
    
    def check_live_interview_urls(self):
        """Check live interview URLs"""
        print("\n🎥 Checking Live Interview URLs")
        print("=" * 40)
        
        urls = [
            f"{self.base_url}/live-interview/?token={self.test_token}",
            f"{self.base_url}/start-interview/?token={self.test_token}",
            f"{self.base_url}/candidate-interview/?token={self.test_token}"
        ]
        
        results = {}
        for url in urls:
            try:
                response = requests.get(url, timeout=5)
                url_name = url.split('/')[-2]
                
                if response.status_code == 200:
                    results[url_name] = True
                    print(f"✅ {url_name}: OK (200)")
                elif response.status_code == 400:
                    results[url_name] = True  # Expected for invalid token
                    print(f"✅ {url_name}: OK (400 - Expected for invalid token)")
                elif response.status_code == 404:
                    results[url_name] = False
                    print(f"❌ {url_name}: FAILED (404 - URL not found)")
                else:
                    results[url_name] = False
                    print(f"⚠️ {url_name}: UNEXPECTED ({response.status_code})")
                    
            except Exception as e:
                url_name = url.split('/')[-2]
                results[url_name] = False
                print(f"❌ {url_name}: ERROR - {e}")
        
        return results
    
    def provide_video_troubleshooting_guide(self):
        """Provide video connection troubleshooting guide"""
        print("\n🔧 Video Connection Troubleshooting Guide")
        print("=" * 60)
        
        print("📋 Common Video Connection Issues and Solutions:")
        print()
        
        print("1. 🎥 Camera/Microphone Access Issues:")
        print("   - Ensure browser has permission to access camera/microphone")
        print("   - Check if camera/microphone is being used by another application")
        print("   - Try refreshing the page and allowing permissions again")
        print()
        
        print("2. 🌐 Network/Firewall Issues:")
        print("   - Check if your firewall is blocking WebRTC connections")
        print("   - Ensure STUN/TURN servers are accessible")
        print("   - Try using a different network (mobile hotspot)")
        print()
        
        print("3. 🔌 WebRTC Configuration Issues:")
        print("   - Check browser console for WebRTC errors")
        print("   - Ensure HTTPS is used for camera access (required by browsers)")
        print("   - Try using Chrome or Firefox (better WebRTC support)")
        print()
        
        print("4. 🖥️ Browser Compatibility:")
        print("   - Use Chrome, Firefox, or Edge (latest versions)")
        print("   - Disable browser extensions that might interfere")
        print("   - Clear browser cache and cookies")
        print()
        
        print("5. 🔧 Server Configuration:")
        print("   - Ensure Django server is running on port 8000")
        print("   - Check if WebSocket connections are working")
        print("   - Verify nginx configuration for WebSocket support")
        print()
        
        print("📋 Debug Steps:")
        print("   1. Open browser developer tools (F12)")
        print("   2. Go to Console tab")
        print("   3. Look for WebRTC-related errors")
        print("   4. Check Network tab for failed requests")
        print("   5. Try the live interview feature and monitor console logs")
    
    async def run_comprehensive_debug(self):
        """Run comprehensive video connection debugging"""
        print("🔍 Video Connection Debug Session")
        print("=" * 60)
        print(f"⏰ Started at: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
        # Check server status
        server_ok = self.check_server_status()
        
        # Check WebSocket health
        websocket_health_ok = self.check_websocket_health()
        
        # Test WebSocket connections
        websocket_results = await self.test_websocket_connections()
        
        # Check live interview URLs
        url_results = self.check_live_interview_urls()
        
        # Summary
        print("\n📊 Debug Summary")
        print("=" * 60)
        
        print(f"Django Server: {'✅ OK' if server_ok else '❌ FAILED'}")
        print(f"WebSocket Health: {'✅ OK' if websocket_health_ok else '❌ FAILED'}")
        print(f"WebSocket Connections: {'✅ OK' if all(websocket_results.values()) else '❌ FAILED'}")
        print(f"Live Interview URLs: {'✅ OK' if all(url_results.values()) else '❌ FAILED'}")
        
        # Overall status
        all_ok = server_ok and websocket_health_ok and all(websocket_results.values()) and all(url_results.values())
        
        print(f"\n🎯 Overall Status: {'✅ ALL SYSTEMS OK' if all_ok else '⚠️ ISSUES DETECTED'}")
        
        if all_ok:
            print("\n🎉 Video connection infrastructure is working!")
            print("📋 If video still doesn't work, check browser console for WebRTC errors")
        else:
            print("\n⚠️ Infrastructure issues detected")
            print("📋 Please fix the failed components above")
        
        # Provide troubleshooting guide
        self.provide_video_troubleshooting_guide()
        
        return all_ok

async def main():
    """Main function"""
    debugger = VideoConnectionDebugger()
    success = await debugger.run_comprehensive_debug()
    
    if success:
        print("\n✅ Video connection debugging completed successfully!")
        print("📋 The video connection infrastructure is working correctly")
    else:
        print("\n❌ Video connection debugging found issues")
        print("📋 Please address the issues above before testing video")

if __name__ == "__main__":
    asyncio.run(main())

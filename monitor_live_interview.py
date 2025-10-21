#!/usr/bin/env python3
"""
Live Interview Monitoring Script
- Monitors WebSocket connections
- Tests live interview functionality
- Provides real-time status updates
"""
import asyncio
import websockets
import json
import requests
import time
import sys

class LiveInterviewMonitor:
    def __init__(self):
        self.base_url = "http://localhost:8000"
        self.websocket_url = "ws://localhost:8000/ws/interview"
        self.test_token = "monitor-test-token-123"
        
    def check_server_status(self):
        """Check if Django server is running"""
        try:
            response = requests.get(f"{self.base_url}/", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def check_websocket_health(self):
        """Check WebSocket health endpoint"""
        try:
            response = requests.get(f"{self.base_url}/ws-health/", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return data['status'] == 'ok'
            return False
        except:
            return False
    
    async def test_websocket_connection(self, user_type="interviewer"):
        """Test WebSocket connection"""
        try:
            uri = f"{self.websocket_url}/{self.test_token}/{user_type}/"
            async with websockets.connect(uri) as websocket:
                # Send test message
                test_message = {
                    "type": "monitor_test",
                    "message": "Live interview monitoring test",
                    "user": user_type,
                    "timestamp": time.time()
                }
                await websocket.send(json.dumps(test_message))
                
                # Wait for any response
                try:
                    response = await asyncio.wait_for(websocket.recv(), timeout=2.0)
                    return True, f"Response received: {response}"
                except asyncio.TimeoutError:
                    return True, "Connection successful (no response expected)"
        except Exception as e:
            return False, str(e)
    
    def test_live_interview_urls(self):
        """Test live interview URL endpoints"""
        urls = [
            f"{self.base_url}/live-interview/?token={self.test_token}",
            f"{self.base_url}/start-interview/?token={self.test_token}",
            f"{self.base_url}/candidate-interview/?token={self.test_token}"
        ]
        
        results = {}
        for url in urls:
            try:
                response = requests.get(url, timeout=5)
                results[url] = {
                    "status_code": response.status_code,
                    "success": response.status_code in [200, 400],  # 400 is expected for invalid token
                    "content_length": len(response.content)
                }
            except Exception as e:
                results[url] = {
                    "status_code": "ERROR",
                    "success": False,
                    "error": str(e)
                }
        
        return results
    
    async def run_monitoring_cycle(self):
        """Run one monitoring cycle"""
        print(f"\n🔍 Live Interview Monitoring - {time.strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
        # Check server status
        server_ok = self.check_server_status()
        print(f"🌐 Django Server: {'✅ RUNNING' if server_ok else '❌ DOWN'}")
        
        if not server_ok:
            print("❌ Django server is not running. Please start it first.")
            return False
        
        # Check WebSocket health
        websocket_health = self.check_websocket_health()
        print(f"🔌 WebSocket Health: {'✅ OK' if websocket_health else '❌ FAILED'}")
        
        # Test WebSocket connections
        print("\n🧪 Testing WebSocket Connections:")
        
        # Test interviewer connection
        interviewer_ok, interviewer_msg = await self.test_websocket_connection("interviewer")
        print(f"   Interviewer: {'✅ OK' if interviewer_ok else '❌ FAILED'}")
        if not interviewer_ok:
            print(f"      Error: {interviewer_msg}")
        
        # Test candidate connection
        candidate_ok, candidate_msg = await self.test_websocket_connection("candidate")
        print(f"   Candidate: {'✅ OK' if candidate_ok else '❌ FAILED'}")
        if not candidate_ok:
            print(f"      Error: {candidate_msg}")
        
        # Test live interview URLs
        print("\n🎥 Testing Live Interview URLs:")
        url_results = self.test_live_interview_urls()
        
        for url, result in url_results.items():
            if result["success"]:
                status = "✅ OK"
            elif result["status_code"] == 400:
                status = "✅ OK (Expected 400 for invalid token)"
            else:
                status = "❌ FAILED"
            print(f"   {url.split('/')[-2]}: {status} (Status: {result['status_code']})")
        
        # Overall status
        all_websocket_ok = interviewer_ok and candidate_ok
        all_urls_ok = all(result["success"] or result["status_code"] == 400 for result in url_results.values())
        
        overall_status = "✅ ALL SYSTEMS OPERATIONAL" if (server_ok and websocket_health and all_websocket_ok and all_urls_ok) else "⚠️ SOME ISSUES DETECTED"
        
        print(f"\n📊 Overall Status: {overall_status}")
        
        return server_ok and websocket_health and all_websocket_ok and all_urls_ok
    
    async def continuous_monitoring(self, interval=30):
        """Run continuous monitoring"""
        print("🚀 Starting Live Interview Continuous Monitoring")
        print("=" * 60)
        print(f"📊 Monitoring interval: {interval} seconds")
        print("🛑 Press Ctrl+C to stop")
        print("=" * 60)
        
        try:
            while True:
                await self.run_monitoring_cycle()
                print(f"\n⏰ Next check in {interval} seconds...")
                await asyncio.sleep(interval)
        except KeyboardInterrupt:
            print("\n🛑 Monitoring stopped by user")
        except Exception as e:
            print(f"\n❌ Monitoring error: {e}")

async def main():
    """Main function"""
    monitor = LiveInterviewMonitor()
    
    if len(sys.argv) > 1 and sys.argv[1] == "continuous":
        # Run continuous monitoring
        interval = int(sys.argv[2]) if len(sys.argv) > 2 else 30
        await monitor.continuous_monitoring(interval)
    else:
        # Run single monitoring cycle
        success = await monitor.run_monitoring_cycle()
        
        if success:
            print("\n🎉 All systems are working correctly!")
            print("📋 Live interview feature is ready for use.")
        else:
            print("\n⚠️ Some issues detected. Please check the logs above.")
            print("📋 Refer to the deployment guide for troubleshooting.")

if __name__ == "__main__":
    asyncio.run(main())

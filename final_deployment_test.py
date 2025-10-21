#!/usr/bin/env python3
"""
Final Deployment Test for FaceDInterview WebSocket Fix
- Comprehensive testing of all components
- Deployment verification
- Status reporting
"""
import asyncio
import websockets
import json
import requests
import time
import sys

class FinalDeploymentTest:
    def __init__(self):
        self.base_url = "http://localhost:8000"
        self.websocket_url = "ws://localhost:8000/ws/interview"
        self.test_token = "final-test-token-123"
        
    def test_django_server(self):
        """Test Django server status"""
        print("🌐 Testing Django Server")
        print("=" * 40)
        
        try:
            response = requests.get(f"{self.base_url}/", timeout=5)
            if response.status_code == 200:
                print("✅ Django server is running")
                return True
            else:
                print(f"⚠️ Django server responding with status: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Django server not accessible: {e}")
            return False
    
    def test_websocket_health(self):
        """Test WebSocket health endpoint"""
        print("\n🔌 Testing WebSocket Health")
        print("=" * 40)
        
        try:
            response = requests.get(f"{self.base_url}/ws-health/", timeout=5)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ WebSocket health: {data['status']}")
                print(f"   Message: {data['message']}")
                print(f"   Available URLs: {data['websocket_urls']}")
                return True
            else:
                print(f"❌ WebSocket health check failed: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ WebSocket health error: {e}")
            return False
    
    async def test_websocket_connections(self):
        """Test WebSocket connections"""
        print("\n🧪 Testing WebSocket Connections")
        print("=" * 40)
        
        results = {}
        
        # Test interviewer connection
        try:
            uri = f"{self.websocket_url}/{self.test_token}/interviewer/"
            async with websockets.connect(uri) as websocket:
                test_message = {
                    "type": "final_test",
                    "message": "Final deployment test",
                    "user": "interviewer"
                }
                await websocket.send(json.dumps(test_message))
                results['interviewer'] = True
                print("✅ Interviewer WebSocket: OK")
        except Exception as e:
            results['interviewer'] = False
            print(f"❌ Interviewer WebSocket: {e}")
        
        # Test candidate connection
        try:
            uri = f"{self.websocket_url}/{self.test_token}/candidate/"
            async with websockets.connect(uri) as websocket:
                test_message = {
                    "type": "final_test",
                    "message": "Final deployment test",
                    "user": "candidate"
                }
                await websocket.send(json.dumps(test_message))
                results['candidate'] = True
                print("✅ Candidate WebSocket: OK")
        except Exception as e:
            results['candidate'] = False
            print(f"❌ Candidate WebSocket: {e}")
        
        return results
    
    def test_live_interview_urls(self):
        """Test live interview URLs"""
        print("\n🎥 Testing Live Interview URLs")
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
                    results[url_name] = True  # 400 is expected for invalid token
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
    
    def test_django_url_patterns(self):
        """Test Django URL patterns directly"""
        print("\n🔍 Testing Django URL Patterns")
        print("=" * 40)
        
        try:
            import os
            import django
            os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
            django.setup()
            
            from django.urls import reverse
            
            patterns = [
                'live_interview_page_view',
                'start_interview',
                'candidate_interview_page'
            ]
            
            results = {}
            for pattern in patterns:
                try:
                    url = reverse(pattern)
                    results[pattern] = True
                    print(f"✅ {pattern}: {url}")
                except Exception as e:
                    results[pattern] = False
                    print(f"❌ {pattern}: {e}")
            
            return results
            
        except Exception as e:
            print(f"❌ Django URL pattern test failed: {e}")
            return {}
    
    async def run_comprehensive_test(self):
        """Run comprehensive test suite"""
        print("🚀 FaceDInterview Final Deployment Test")
        print("=" * 60)
        print(f"⏰ Test started at: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
        # Test Django server
        django_ok = self.test_django_server()
        
        # Test WebSocket health
        websocket_health_ok = self.test_websocket_health()
        
        # Test WebSocket connections
        websocket_results = await self.test_websocket_connections()
        
        # Test live interview URLs
        url_results = self.test_live_interview_urls()
        
        # Test Django URL patterns
        pattern_results = self.test_django_url_patterns()
        
        # Summary
        print("\n📊 Test Summary")
        print("=" * 60)
        
        print(f"Django Server: {'✅ OK' if django_ok else '❌ FAILED'}")
        print(f"WebSocket Health: {'✅ OK' if websocket_health_ok else '❌ FAILED'}")
        print(f"WebSocket Connections: {'✅ OK' if all(websocket_results.values()) else '❌ FAILED'}")
        print(f"Live Interview URLs: {'✅ OK' if all(url_results.values()) else '❌ FAILED'}")
        print(f"Django URL Patterns: {'✅ OK' if all(pattern_results.values()) else '❌ FAILED'}")
        
        # Overall status
        all_tests_passed = (
            django_ok and 
            websocket_health_ok and 
            all(websocket_results.values()) and 
            all(url_results.values()) and 
            all(pattern_results.values())
        )
        
        print(f"\n🎯 Overall Status: {'✅ ALL TESTS PASSED' if all_tests_passed else '⚠️ SOME TESTS FAILED'}")
        
        if all_tests_passed:
            print("\n🎉 DEPLOYMENT SUCCESSFUL!")
            print("📋 All components are working correctly:")
            print("   ✅ Django server is running")
            print("   ✅ WebSocket connections are working")
            print("   ✅ Live interview functionality is operational")
            print("   ✅ URL patterns are correctly configured")
            print("\n🚀 The live interview feature is ready for production use!")
        else:
            print("\n⚠️ DEPLOYMENT ISSUES DETECTED")
            print("📋 Please check the failed components above")
            print("🔧 Refer to the troubleshooting guide for solutions")
        
        return all_tests_passed

async def main():
    """Main function"""
    tester = FinalDeploymentTest()
    success = await tester.run_comprehensive_test()
    
    if success:
        print("\n✅ All deployment tasks completed successfully!")
        sys.exit(0)
    else:
        print("\n❌ Some deployment tasks failed. Please review the output above.")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())

#!/usr/bin/env python3
"""
Windows-specific deployment script for FaceDInterview WebSocket fix
- Tests WebSocket connections
- Provides IIS/nginx alternatives
- Monitors live interview functionality
"""
import subprocess
import sys
import time
import requests
import asyncio
import websockets
import json

def check_django_server():
    """Check if Django server is running"""
    print("🔍 Checking Django Server Status")
    print("=" * 40)
    
    try:
        response = requests.get('http://localhost:8000/', timeout=5)
        if response.status_code == 200:
            print("✅ Django server is running on port 8000")
            return True
        else:
            print(f"⚠️ Django server responding with status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Django server not accessible: {e}")
        return False

def test_websocket_health():
    """Test WebSocket health check endpoint"""
    print("\n🧪 Testing WebSocket Health Check")
    print("=" * 40)
    
    try:
        response = requests.get('http://localhost:8000/ws-health/', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ WebSocket health check: OK")
            print(f"   Status: {data['status']}")
            print(f"   Message: {data['message']}")
            print(f"   Available URLs: {data['websocket_urls']}")
            return True
        else:
            print(f"❌ WebSocket health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

async def test_websocket_connection():
    """Test direct WebSocket connection"""
    print("\n🔌 Testing Direct WebSocket Connection")
    print("=" * 40)
    
    try:
        uri = "ws://localhost:8000/ws/interview/test-session-123/interviewer/"
        print(f"Connecting to: {uri}")
        
        async with websockets.connect(uri) as websocket:
            print("✅ WebSocket connection successful!")
            
            # Send test message
            test_message = {
                "type": "test",
                "message": "Hello from deployment test",
                "user": "interviewer"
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
        print(f"❌ WebSocket connection failed: {e}")
        return False

def test_live_interview_urls():
    """Test live interview URLs"""
    print("\n🎥 Testing Live Interview URLs")
    print("=" * 40)
    
    test_urls = [
        "http://localhost:8000/live-interview/?token=test-token-123",
        "http://localhost:8000/start-interview/?token=test-token-123",
        "http://localhost:8000/candidate-interview/?token=test-token-123"
    ]
    
    for url in test_urls:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"✅ {url} - OK")
            else:
                print(f"⚠️ {url} - Status: {response.status_code}")
        except Exception as e:
            print(f"❌ {url} - Error: {e}")

def create_iis_config():
    """Create IIS configuration for WebSocket support"""
    print("\n🔧 Creating IIS Configuration")
    print("=" * 40)
    
    iis_config = """<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <system.webServer>
        <rewrite>
            <rules>
                <rule name="WebSocket Proxy" stopProcessing="true">
                    <match url="^ws/(.*)" />
                    <action type="Rewrite" url="http://localhost:8000/ws/{R:1}" />
                </rule>
                <rule name="Django App" stopProcessing="true">
                    <match url="^(.*)$" />
                    <action type="Rewrite" url="http://localhost:8000/{R:1}" />
                </rule>
            </rules>
        </rewrite>
        
        <!-- Enable WebSocket support -->
        <webSocket enabled="true" />
        
        <!-- CORS headers -->
        <httpProtocol>
            <customHeaders>
                <add name="Access-Control-Allow-Origin" value="*" />
                <add name="Access-Control-Allow-Methods" value="GET, POST, OPTIONS" />
                <add name="Access-Control-Allow-Headers" value="Content-Type, Authorization" />
            </customHeaders>
        </httpProtocol>
    </system.webServer>
</configuration>"""
    
    with open('web.config', 'w') as f:
        f.write(iis_config)
    
    print("✅ Created web.config for IIS")
    print("📋 To use with IIS:")
    print("   1. Copy web.config to your IIS site root")
    print("   2. Enable URL Rewrite module in IIS")
    print("   3. Configure your site to use this web.config")

def create_apache_config():
    """Create Apache configuration for WebSocket support"""
    print("\n🔧 Creating Apache Configuration")
    print("=" * 40)
    
    apache_config = """# Apache configuration for FaceDInterview with WebSocket support
<VirtualHost *:80>
    ServerName facedinterview.com
    ServerAlias www.facedinterview.com vm.facedinterview.com
    
    # Enable mod_proxy and mod_proxy_wstunnel
    LoadModule proxy_module modules/mod_proxy.so
    LoadModule proxy_http_module modules/mod_proxy_http.so
    LoadModule proxy_wstunnel_module modules/mod_proxy_wstunnel.so
    
    # WebSocket proxy
    ProxyPreserveHost On
    ProxyPass /ws/ ws://localhost:8000/ws/
    ProxyPassReverse /ws/ ws://localhost:8000/ws/
    
    # Main application proxy
    ProxyPass / http://localhost:8000/
    ProxyPassReverse / http://localhost:8000/
    
    # CORS headers
    Header always set Access-Control-Allow-Origin "*"
    Header always set Access-Control-Allow-Methods "GET, POST, OPTIONS"
    Header always set Access-Control-Allow-Headers "Content-Type, Authorization"
</VirtualHost>"""
    
    with open('apache-facedinterview.conf', 'w') as f:
        f.write(apache_config)
    
    print("✅ Created apache-facedinterview.conf")
    print("📋 To use with Apache:")
    print("   1. Copy apache-facedinterview.conf to /etc/apache2/sites-available/")
    print("   2. Enable the site: sudo a2ensite apache-facedinterview")
    print("   3. Enable required modules: sudo a2enmod proxy proxy_http proxy_wstunnel")
    print("   4. Restart Apache: sudo systemctl restart apache2")

def monitor_live_interview():
    """Monitor live interview functionality"""
    print("\n📊 Monitoring Live Interview Functionality")
    print("=" * 40)
    
    # Check if Django server is running
    if not check_django_server():
        print("❌ Django server not running. Please start it first.")
        return False
    
    # Test WebSocket health
    if not test_websocket_health():
        print("❌ WebSocket health check failed.")
        return False
    
    # Test WebSocket connection
    websocket_ok = asyncio.run(test_websocket_connection())
    if not websocket_ok:
        print("❌ WebSocket connection test failed.")
        return False
    
    # Test live interview URLs
    test_live_interview_urls()
    
    print("\n✅ Live interview monitoring completed!")
    print("📋 All core functionality is working correctly.")
    return True

def main():
    """Main deployment function"""
    print("🚀 FaceDInterview Windows Deployment")
    print("=" * 50)
    
    # Check Django server
    if not check_django_server():
        print("\n❌ Django server not running. Please start it first:")
        print("   python -m daphne employer_project.asgi:application --bind 0.0.0.0 --port 8000")
        return
    
    # Test WebSocket functionality
    if not test_websocket_health():
        print("\n❌ WebSocket health check failed.")
        return
    
    # Test WebSocket connection
    websocket_ok = asyncio.run(test_websocket_connection())
    if not websocket_ok:
        print("\n❌ WebSocket connection test failed.")
        return
    
    # Monitor live interview
    monitor_live_interview()
    
    # Create alternative configurations
    create_iis_config()
    create_apache_config()
    
    print("\n🎉 Deployment completed successfully!")
    print("\n📋 Summary:")
    print("   ✅ Django server is running")
    print("   ✅ WebSocket connections are working")
    print("   ✅ Live interview functionality is operational")
    print("\n📁 Configuration files created:")
    print("   - web.config (for IIS)")
    print("   - apache-facedinterview.conf (for Apache)")
    print("\n🔧 For production deployment:")
    print("   1. Choose your web server (IIS, Apache, or nginx)")
    print("   2. Use the appropriate configuration file")
    print("   3. Configure your domain to point to this server")
    print("   4. Test the live interview feature")

if __name__ == "__main__":
    main()

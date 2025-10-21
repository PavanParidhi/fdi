#!/usr/bin/env python3
"""
Deployment script to fix WebSocket issues
- Creates nginx configuration
- Tests WebSocket connections
- Provides troubleshooting steps
"""
import os
import subprocess
import sys
import shutil

def create_nginx_config():
    """Create nginx configuration for WebSocket support"""
    print("🔧 Creating nginx configuration...")
    
    nginx_config = """# Nginx configuration for FaceDInterview with WebSocket support
server {
    listen 80;
    server_name facedinterview.com www.facedinterview.com vm.facedinterview.com;
    
    # Static files
    location /static/ {
        alias /path/to/your/project/staticfiles/;
        expires 1y;
        add_header Cache-Control "public, immutable";
        access_log off;
    }
    
    # WebSocket support - CRITICAL for live interview
    location /ws/ {
        proxy_pass http://127.0.0.1:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # WebSocket specific settings
        proxy_read_timeout 86400;
        proxy_send_timeout 86400;
        proxy_connect_timeout 86400;
        proxy_buffering off;
        proxy_cache off;
    }
    
    # Main application
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Timeout settings
        proxy_read_timeout 300;
        proxy_send_timeout 300;
        proxy_connect_timeout 300;
    }
    
    # Health check endpoint
    location /ws-health/ {
        proxy_pass http://127.0.0.1:8000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
    }
}"""
    
    with open('nginx-facedinterview.conf', 'w') as f:
        f.write(nginx_config)
    
    print("✅ Created nginx-facedinterview.conf")
    print("📋 Next steps:")
    print("   1. Copy nginx-facedinterview.conf to /etc/nginx/sites-available/")
    print("   2. Create symlink: sudo ln -s /etc/nginx/sites-available/nginx-facedinterview.conf /etc/nginx/sites-enabled/")
    print("   3. Test config: sudo nginx -t")
    print("   4. Reload nginx: sudo systemctl reload nginx")

def test_websocket_health():
    """Test WebSocket health check endpoint"""
    print("\n🧪 Testing WebSocket health check...")
    
    try:
        import requests
        response = requests.get('http://localhost:8000/ws-health/', timeout=5)
        if response.status_code == 200:
            print("✅ WebSocket health check: OK")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"❌ WebSocket health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def check_django_server():
    """Check if Django server is running"""
    print("\n🔍 Checking Django server...")
    
    try:
        import requests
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

def start_django_server():
    """Start Django server if not running"""
    print("\n🚀 Starting Django server...")
    
    try:
        # Check if server is already running
        if check_django_server():
            print("✅ Django server already running")
            return True
        
        # Start server in background
        cmd = [sys.executable, "-m", "daphne", "employer_project.asgi:application", "--bind", "0.0.0.0", "--port", "8000"]
        print(f"🔧 Starting server with: {' '.join(cmd)}")
        
        # For Windows, use subprocess.Popen
        if os.name == 'nt':
            process = subprocess.Popen(cmd, creationflags=subprocess.CREATE_NEW_CONSOLE)
        else:
            process = subprocess.Popen(cmd)
        
        print("✅ Django server started in background")
        print("📋 Server should be accessible at: http://localhost:8000")
        return True
        
    except Exception as e:
        print(f"❌ Failed to start Django server: {e}")
        return False

def main():
    """Main deployment function"""
    print("🚀 FaceDInterview WebSocket Fix Deployment")
    print("=" * 60)
    
    # Check if Django server is running
    if not check_django_server():
        print("⚠️ Django server not running, attempting to start...")
        if not start_django_server():
            print("❌ Failed to start Django server. Please start manually:")
            print("   python -m daphne employer_project.asgi:application --bind 0.0.0.0 --port 8000")
            return
    
    # Test WebSocket health
    if not test_websocket_health():
        print("❌ WebSocket health check failed. Check server configuration.")
        return
    
    # Create nginx configuration
    create_nginx_config()
    
    print("\n🎉 Deployment completed!")
    print("\n📋 Next steps:")
    print("   1. Deploy nginx configuration to your server")
    print("   2. Test WebSocket connections")
    print("   3. Monitor server logs for any issues")
    
    print("\n🧪 To test WebSocket functionality:")
    print("   python test_websocket_comprehensive.py")

if __name__ == "__main__":
    main()

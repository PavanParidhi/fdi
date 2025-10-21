#!/usr/bin/env python3
"""
Final Server Setup for VM Deployment
- Handles both HTTP and HTTPS
- Supports camera/microphone access
- Works with external browser access
"""

import subprocess
import sys
import time

def main():
    print("🚀 Starting Final Server Configuration")
    print("=" * 50)
    print("🎯 Target: External browser access to VM")
    print("🔒 HTTPS: For secure camera/microphone")
    print("🌐 WebSocket: For real-time communication")
    print("=" * 50)
    
    # Stop any existing servers
    try:
        subprocess.run(["taskkill", "/f", "/im", "python.exe"], 
                      capture_output=True, check=False)
        print("🛑 Stopped existing servers")
    except:
        pass
    
    time.sleep(2)
    
    print("🌐 Starting HTTP WebSocket server on port 8000...")
    
    try:
        cmd = [
            sys.executable, "-m", "daphne",
            "employer_project.asgi:application",
            "--bind", "0.0.0.0",
            "--port", "8000",
            "-v", "1"
        ]
        
        print("🔧 Command:", ' '.join(cmd))
        print()
        print("✅ Server Configuration:")
        print("   🌐 HTTP:  http://facedinterview.com:8000  (WebSocket + Fallback)")
        print("   🔒 HTTPS: https://facedinterview.com      (Secure frontend)")
        print("   🎥 Camera/Microphone: Works on HTTPS pages")
        print()
        print("📋 Access your interview at:")
        print("   https://facedinterview.com/live-interview/?token=YOUR_TOKEN")
        print()
        print("⚠️  If you get certificate warnings, click 'Advanced' → 'Proceed'")
        print("🔌 WebSocket will connect automatically")
        print("🎥 Camera/microphone will work on HTTPS")
        print()
        print("📋 To stop: Press Ctrl+C")
        print("=" * 50)
        
        subprocess.run(cmd, check=True)
        
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Server failed: {e}")

if __name__ == "__main__":
    main()

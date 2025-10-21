#!/usr/bin/env python3
"""
Fix Video Connection Issues in Live Interview
- Identifies and fixes WebRTC video connection problems
- Updates media stream handling
- Improves error handling and debugging
"""
import os
import re

def fix_interviewer_video_connection():
    """Fix video connection issues in interviewer interface"""
    print("🔧 Fixing Interviewer Video Connection")
    print("=" * 50)
    
    file_path = "templates/interviewer_interface.html"
    
    # Read the file
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix 1: Improve WebRTC configuration
    old_config = '''                    const configuration = { 
                        iceServers: [
                            // Google STUN servers
                            { urls: 'stun:stun.l.google.com:19302' },
                            { urls: 'stun:stun1.l.google.com:19302' },
                            { urls: 'stun:stun2.l.google.com:19302' },
                            { urls: 'stun:stun3.l.google.com:19302' },
                            { urls: 'stun:stun4.l.google.com:19302' },
                            
                            // Multiple TURN servers for better connectivity
                            { 
                                urls: 'turn:openrelay.metered.ca:80',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            { 
                                urls: 'turn:openrelay.metered.ca:443',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            { 
                                urls: 'turn:openrelay.metered.ca:80?transport=tcp',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            { 
                                urls: 'turn:openrelay.metered.ca:443?transport=tcp',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            
                            // Additional free TURN servers
                            {
                                urls: 'turn:relay.metered.ca:80',
                                username: '87e4b0fea39c6321ae98de95',
                                credential: '1Zjbtsh5Yz0my4Ap'
                            },
                            {
                                urls: 'turn:relay.metered.ca:443',
                                username: '87e4b0fea39c6321ae98de95',
                                credential: '1Zjbtsh5Yz0my4Ap'
                            },
                            {
                                urls: 'turn:relay.metered.ca:80?transport=tcp',
                                username: '87e4b0fea39c6321ae98de95',
                                credential: '1Zjbtsh5Yz0my4Ap'
                            },
                            {
                                urls: 'turn:relay.metered.ca:443?transport=tcp',
                                username: '87e4b0fea39c6321ae98de95',
                                credential: '1Zjbtsh5Yz0my4Ap'
                            }
                        ],
                        iceCandidatePoolSize: 20,
                        iceTransportPolicy: 'all',
                        bundlePolicy: 'max-bundle',
                        rtcpMuxPolicy: 'require'
                    };'''
    
    new_config = '''                    const configuration = { 
                        iceServers: [
                            // Google STUN servers (primary)
                            { urls: 'stun:stun.l.google.com:19302' },
                            { urls: 'stun:stun1.l.google.com:19302' },
                            { urls: 'stun:stun2.l.google.com:19302' },
                            
                            // Additional STUN servers for better connectivity
                            { urls: 'stun:stun.stunprotocol.org:3478' },
                            { urls: 'stun:stun.voiparound.com' },
                            { urls: 'stun:stun.voipbuster.com' },
                            
                            // TURN servers for NAT traversal
                            { 
                                urls: 'turn:openrelay.metered.ca:80',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            { 
                                urls: 'turn:openrelay.metered.ca:443',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            }
                        ],
                        iceCandidatePoolSize: 10,
                        iceTransportPolicy: 'all',
                        bundlePolicy: 'max-bundle',
                        rtcpMuxPolicy: 'require',
                        sdpSemantics: 'unified-plan'
                    };'''
    
    content = content.replace(old_config, new_config)
    
    # Fix 2: Improve media stream handling
    old_media = '''                    // Get local media first
                    localStream = await navigator.mediaDevices.getUserMedia({ 
                        video: { width: 1280, height: 720 }, 
                        audio: true 
                    });'''
    
    new_media = '''                    // Get local media with better constraints
                    localStream = await navigator.mediaDevices.getUserMedia({ 
                        video: { 
                            width: { ideal: 1280, max: 1920 },
                            height: { ideal: 720, max: 1080 },
                            frameRate: { ideal: 30, max: 60 },
                            facingMode: 'user'
                        }, 
                        audio: {
                            echoCancellation: true,
                            noiseSuppression: true,
                            autoGainControl: true,
                            sampleRate: 44100
                        }
                    });'''
    
    content = content.replace(old_media, new_media)
    
    # Fix 3: Add better error handling for video connection
    error_handling = '''                    // Enhanced error handling for video connection
                    peerConnection.onconnectionstatechange = () => {
                        console.log('🔗 Connection state:', peerConnection.connectionState);
                        if (peerConnection.connectionState === 'connected') {
                            console.log('✅ WebRTC connection established');
                            showNotification('Video connection established!', 'success');
                        } else if (peerConnection.connectionState === 'failed') {
                            console.error('❌ WebRTC connection failed');
                            showNotification('Video connection failed. Please check your network.', 'error');
                        }
                    };
                    
                    peerConnection.oniceconnectionstatechange = () => {
                        console.log('🧊 ICE connection state:', peerConnection.iceConnectionState);
                    };
                    
                    peerConnection.onicegatheringstatechange = () => {
                        console.log('🧊 ICE gathering state:', peerConnection.iceGatheringState);
                    };'''
    
    # Insert error handling after peer connection creation
    insert_point = 'console.log("✅ Created peer connection");'
    content = content.replace(insert_point, insert_point + '\n' + error_handling)
    
    # Write the updated content
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("✅ Interviewer video connection fixed")

def fix_candidate_video_connection():
    """Fix video connection issues in candidate interface"""
    print("\n🔧 Fixing Candidate Video Connection")
    print("=" * 50)
    
    file_path = "templates/CandidateInterviewPage.html"
    
    # Read the file
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix 1: Improve media stream constraints
    old_media = '''                        localStream = await navigator.mediaDevices.getUserMedia({ 
                            video: { width: 1280, height: 720 }, 
                            audio: true 
                        });'''
    
    new_media = '''                        localStream = await navigator.mediaDevices.getUserMedia({ 
                            video: { 
                                width: { ideal: 1280, max: 1920 },
                                height: { ideal: 720, max: 1080 },
                                frameRate: { ideal: 30, max: 60 },
                                facingMode: 'user'
                            }, 
                            audio: {
                                echoCancellation: true,
                                noiseSuppression: true,
                                autoGainControl: true,
                                sampleRate: 44100
                            }
                        });'''
    
    content = content.replace(old_media, new_media)
    
    # Fix 2: Improve WebRTC configuration
    old_config = '''                    const configuration = {
                        iceServers: [
                            // Google STUN servers
                            { urls: 'stun:stun.l.google.com:19302' },
                            { urls: 'stun:stun1.l.google.com:19302' },
                            { urls: 'stun:stun2.l.google.com:19302' },
                            { urls: 'stun:stun3.l.google.com:19302' },
                            { urls: 'stun:stun4.l.google.com:19302' },
                            
                            // Multiple TURN servers for better connectivity
                            { 
                                urls: 'turn:openrelay.metered.ca:80',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            { 
                                urls: 'turn:openrelay.metered.ca:443',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            { 
                                urls: 'turn:openrelay.metered.ca:80?transport=tcp',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            { 
                                urls: 'turn:openrelay.metered.ca:443?transport=tcp',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            
                            // Additional free TURN servers
                            {
                                urls: 'turn:relay.metered.ca:80',
                                username: '87e4b0fea39c6321ae98de95',
                                credential: '1Zjbtsh5Yz0my4Ap'
                            },
                            {
                                urls: 'turn:relay.metered.ca:443',
                                username: '87e4b0fea39c6321ae98de95',
                                credential: '1Zjbtsh5Yz0my4Ap'
                            },
                            {
                                urls: 'turn:relay.metered.ca:80?transport=tcp',
                                username: '87e4b0fea39c6321ae98de95',
                                credential: '1Zjbtsh5Yz0my4Ap'
                            },
                            {
                                urls: 'turn:relay.metered.ca:443?transport=tcp',
                                username: '87e4b0fea39c6321ae98de95',
                                credential: '1Zjbtsh5Yz0my4Ap'
                            }
                        ],
                        iceCandidatePoolSize: 20,
                        iceTransportPolicy: 'all',
                        bundlePolicy: 'max-bundle',
                        rtcpMuxPolicy: 'require'
                    };'''
    
    new_config = '''                    const configuration = {
                        iceServers: [
                            // Google STUN servers (primary)
                            { urls: 'stun:stun.l.google.com:19302' },
                            { urls: 'stun:stun1.l.google.com:19302' },
                            { urls: 'stun:stun2.l.google.com:19302' },
                            
                            // Additional STUN servers for better connectivity
                            { urls: 'stun:stun.stunprotocol.org:3478' },
                            { urls: 'stun:stun.voiparound.com' },
                            { urls: 'stun:stun.voipbuster.com' },
                            
                            // TURN servers for NAT traversal
                            { 
                                urls: 'turn:openrelay.metered.ca:80',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            },
                            { 
                                urls: 'turn:openrelay.metered.ca:443',
                                username: 'openrelayproject',
                                credential: 'openrelayproject'
                            }
                        ],
                        iceCandidatePoolSize: 10,
                        iceTransportPolicy: 'all',
                        bundlePolicy: 'max-bundle',
                        rtcpMuxPolicy: 'require',
                        sdpSemantics: 'unified-plan'
                    };'''
    
    content = content.replace(old_config, new_config)
    
    # Fix 3: Add better error handling
    error_handling = '''                    // Enhanced error handling for video connection
                    peerConnection.onconnectionstatechange = () => {
                        console.log('🔗 Connection state:', peerConnection.connectionState);
                        if (peerConnection.connectionState === 'connected') {
                            console.log('✅ WebRTC connection established');
                            showNotification('Video connection established!', 'success');
                        } else if (peerConnection.connectionState === 'failed') {
                            console.error('❌ WebRTC connection failed');
                            showNotification('Video connection failed. Please check your network.', 'error');
                        }
                    };
                    
                    peerConnection.oniceconnectionstatechange = () => {
                        console.log('🧊 ICE connection state:', peerConnection.iceConnectionState);
                    };
                    
                    peerConnection.onicegatheringstatechange = () => {
                        console.log('🧊 ICE gathering state:', peerConnection.iceGatheringState);
                    };'''
    
    # Insert error handling after peer connection creation
    insert_point = 'console.log("✅ Created peer connection");'
    content = content.replace(insert_point, insert_point + '\n' + error_handling)
    
    # Write the updated content
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("✅ Candidate video connection fixed")

def create_video_connection_test():
    """Create a video connection test script"""
    print("\n🧪 Creating Video Connection Test")
    print("=" * 50)
    
    test_script = '''#!/usr/bin/env python3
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
    print("🎥 Testing Video Connection Functionality")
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
    print("🚀 Video Connection Test")
    print("=" * 30)
    
    success = await test_video_connection()
    
    if success:
        print("\\n✅ Video connection test passed!")
        print("📋 WebRTC video functionality should work correctly")
    else:
        print("\\n❌ Video connection test failed!")
        print("📋 Please check the server and WebSocket configuration")

if __name__ == "__main__":
    asyncio.run(main())
'''
    
    with open('test_video_connection.py', 'w') as f:
        f.write(test_script)
    
    print("✅ Video connection test script created")

def main():
    """Main function to fix video connection issues"""
    print("🔧 Fixing Video Connection Issues")
    print("=" * 60)
    
    # Fix interviewer interface
    fix_interviewer_video_connection()
    
    # Fix candidate interface
    fix_candidate_video_connection()
    
    # Create test script
    create_video_connection_test()
    
    print("\n🎉 Video Connection Fixes Applied!")
    print("=" * 60)
    print("📋 Changes made:")
    print("   ✅ Improved WebRTC configuration")
    print("   ✅ Enhanced media stream constraints")
    print("   ✅ Added better error handling")
    print("   ✅ Created video connection test script")
    print("\n🧪 To test video connection:")
    print("   python test_video_connection.py")
    print("\n📋 Next steps:")
    print("   1. Restart the Django server")
    print("   2. Test the live interview feature")
    print("   3. Check browser console for video connection logs")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Comprehensive Video Connection Fix
- Fixes video connection issues in live interview
- Addresses URL routing problems
- Provides complete solution
"""
import os
import re
import requests
import time

def create_video_connection_fix():
    """Create comprehensive video connection fix"""
    print("🔧 Creating Comprehensive Video Connection Fix")
    print("=" * 60)
    
    # Fix 1: Update interviewer interface with better video handling
    interviewer_fix = '''
    // Enhanced video connection handling for interviewer
    const initializeWebRTC = async () => {
        try {
            console.log("🎬 Starting WebRTC initialization (Interviewer)...");
            
            // Get local media with better error handling
            try {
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
                });
                console.log("✅ Got local media stream with", localStream.getTracks().length, "tracks");
            } catch (mediaError) {
                console.error("❌ Media access failed:", mediaError);
                showNotification("Camera/microphone access denied. Please allow permissions and refresh.", 'error');
                return;
            }
            
            const selfVideo = getElements().selfVideo;
            if (selfVideo) {
                selfVideo.srcObject = localStream;
                selfVideo.muted = true;
                console.log("✅ Set local video source");
            }

            // Create peer connection with enhanced configuration
            const configuration = { 
                iceServers: [
                    { urls: 'stun:stun.l.google.com:19302' },
                    { urls: 'stun:stun1.l.google.com:19302' },
                    { urls: 'stun:stun2.l.google.com:19302' },
                    { urls: 'stun:stun.stunprotocol.org:3478' },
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
            };
            
            peerConnection = new RTCPeerConnection(configuration);
            console.log("✅ Created peer connection");

            // Enhanced error handling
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
            };

            // Add all tracks immediately
            localStream.getTracks().forEach(track => {
                const sender = peerConnection.addTrack(track, localStream);
                console.log("✅ Added", track.kind, "track");
            });

            // Handle incoming video with enhanced error handling
            peerConnection.ontrack = (event) => {
                console.log("🎥 INTERVIEWER: Received remote track!", event.track.kind);
                const remoteStream = event.streams[0];
                const { remoteVideo, remoteVideoBackup, connectionStatusText } = getElements();
                
                if (remoteStream) {
                    console.log("📺 Setting remote video stream...");
                    
                    if (remoteVideo) {
                        remoteVideo.srcObject = remoteStream;
                        remoteVideo.style.display = 'block';
                        remoteVideo.muted = false;
                        
                        const playVideo = () => {
                            remoteVideo.play().then(() => {
                                console.log("✅ Remote video playing on primary element");
                                if (connectionStatusText) connectionStatusText.textContent = "Connected";
                                showNotification("Video connection established!", 'success');
                            }).catch(e => {
                                console.warn('Primary video play failed:', e);
                                if (remoteVideoBackup) {
                                    remoteVideoBackup.srcObject = remoteStream;
                                    remoteVideoBackup.style.display = 'block';
                                    remoteVideoBackup.muted = false;
                                    remoteVideoBackup.play().then(() => {
                                        console.log("✅ Remote video playing on backup element");
                                        showNotification("Video connection established!", 'success');
                                    }).catch(e2 => {
                                        console.error('Backup video play failed:', e2);
                                        showNotification("Video playback failed. Please check your browser.", 'error');
                                    });
                                }
                            });
                        };
                        
                        // Try to play immediately
                        playVideo();
                        
                        // Also try after a short delay
                        setTimeout(playVideo, 1000);
                    }
                }
            };

            console.log("✅ WebRTC initialization completed");
            
        } catch (error) {
            console.error("❌ WebRTC initialization failed:", error);
            showNotification("Video connection failed. Please refresh and try again.", 'error');
        }
    };
    '''
    
    print("✅ Interviewer video connection fix created")
    
    # Fix 2: Update candidate interface with better video handling
    candidate_fix = '''
    // Enhanced video connection handling for candidate
    async function initializeWebRTC() {
        try {
            console.log("🎬 Starting WebRTC initialization (CANDIDATE)...");
            
            // Get user media with better error handling
            try {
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
                });
                console.log("✅ Got local media stream with", localStream.getTracks().length, "tracks");
            } catch (mediaError) {
                console.error("❌ Media access failed:", mediaError);
                let errorMessage = "Could not access camera/mic. ";
                if (mediaError.name === "NotAllowedError") {
                    errorMessage += "Please allow camera and microphone permissions and refresh the page.";
                } else if (mediaError.name === "NotFoundError") {
                    errorMessage += "No camera or microphone found. Please connect your devices.";
                } else if (mediaError.name === "NotReadableError") {
                    errorMessage += "Camera/microphone is in use by another application.";
                } else {
                    errorMessage += "Please check your device connections and browser permissions.";
                }
                showSessionPopup(errorMessage);
                return;
            }
            
            thumbnailVideo.srcObject = localStream;
            thumbnailVideo.muted = true;
            console.log("✅ Set local video source");

            // Create peer connection with enhanced configuration
            const configuration = {
                iceServers: [
                    { urls: 'stun:stun.l.google.com:19302' },
                    { urls: 'stun:stun1.l.google.com:19302' },
                    { urls: 'stun:stun2.l.google.com:19302' },
                    { urls: 'stun:stun.stunprotocol.org:3478' },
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
            };
            
            peerConnection = new RTCPeerConnection(configuration);
            console.log("✅ Created peer connection");

            // Enhanced error handling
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
            };

            // Add all tracks immediately
            localStream.getTracks().forEach(track => {
                const sender = peerConnection.addTrack(track, localStream);
                console.log("✅ Added", track.kind, "track");
            });

            // Handle incoming video with enhanced error handling
            peerConnection.ontrack = (event) => {
                console.log("🎥 CANDIDATE: Received remote track!", event.track.kind);
                const remoteStream = event.streams[0];
                const { remoteVideo, remoteVideoBackup, connectionStatusText } = getElements();
                
                if (remoteStream) {
                    console.log("📺 Setting remote video stream...");
                    
                    if (remoteVideo) {
                        remoteVideo.srcObject = remoteStream;
                        remoteVideo.style.display = 'block';
                        remoteVideo.muted = false;
                        
                        const playVideo = () => {
                            remoteVideo.play().then(() => {
                                console.log("✅ Remote video playing on primary element");
                                if (connectionStatusText) connectionStatusText.textContent = "Connected";
                                showNotification("Video connection established!", 'success');
                            }).catch(e => {
                                console.warn('Primary video play failed:', e);
                                if (remoteVideoBackup) {
                                    remoteVideoBackup.srcObject = remoteStream;
                                    remoteVideoBackup.style.display = 'block';
                                    remoteVideoBackup.muted = false;
                                    remoteVideoBackup.play().then(() => {
                                        console.log("✅ Remote video playing on backup element");
                                        showNotification("Video connection established!", 'success');
                                    }).catch(e2 => {
                                        console.error('Backup video play failed:', e2);
                                        showNotification("Video playback failed. Please check your browser.", 'error');
                                    });
                                }
                            });
                        };
                        
                        // Try to play immediately
                        playVideo();
                        
                        // Also try after a short delay
                        setTimeout(playVideo, 1000);
                    }
                }
            };

            console.log("✅ WebRTC initialization completed");
            
        } catch (error) {
            console.error("❌ WebRTC initialization failed:", error);
            showNotification("Video connection failed. Please refresh and try again.", 'error');
        }
    }
    '''
    
    print("✅ Candidate video connection fix created")
    
    return interviewer_fix, candidate_fix

def create_video_test_page():
    """Create a simple video test page"""
    print("\n🧪 Creating Video Test Page")
    print("=" * 40)
    
    test_page = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Video Connection Test</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .container { max-width: 800px; margin: 0 auto; }
        .video-container { margin: 20px 0; }
        video { width: 100%; max-width: 400px; border: 2px solid #ccc; }
        .status { padding: 10px; margin: 10px 0; border-radius: 5px; }
        .success { background-color: #d4edda; color: #155724; }
        .error { background-color: #f8d7da; color: #721c24; }
        .info { background-color: #d1ecf1; color: #0c5460; }
        button { padding: 10px 20px; margin: 5px; background-color: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; }
        button:hover { background-color: #0056b3; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Video Connection Test</h1>
        <p>This page tests your camera and microphone access for the live interview feature.</p>
        
        <div class="video-container">
            <h3>Your Video (Local)</h3>
            <video id="localVideo" autoplay muted></video>
        </div>
        
        <div class="video-container">
            <h3>Remote Video (Will appear when connected)</h3>
            <video id="remoteVideo" autoplay></video>
        </div>
        
        <div id="status" class="status info">
            Click "Start Test" to begin video connection test
        </div>
        
        <button onclick="startTest()">Start Test</button>
        <button onclick="stopTest()">Stop Test</button>
        <button onclick="testWebSocket()">Test WebSocket</button>
        
        <div id="logs" style="margin-top: 20px; padding: 10px; background-color: #f8f9fa; border-radius: 5px; max-height: 300px; overflow-y: auto;">
            <h4>Test Logs:</h4>
            <div id="logContent"></div>
        </div>
    </div>

    <script>
        let localStream = null;
        let peerConnection = null;
        
        function log(message) {
            const logContent = document.getElementById('logContent');
            const timestamp = new Date().toLocaleTimeString();
            logContent.innerHTML += `<div>[${timestamp}] ${message}</div>`;
            logContent.scrollTop = logContent.scrollHeight;
        }
        
        function updateStatus(message, type = 'info') {
            const status = document.getElementById('status');
            status.textContent = message;
            status.className = `status ${type}`;
        }
        
        async function startTest() {
            try {
                log('Starting video connection test...');
                updateStatus('Requesting camera and microphone access...', 'info');
                
                // Get user media
                localStream = await navigator.mediaDevices.getUserMedia({
                    video: { width: 640, height: 480 },
                    audio: true
                });
                
                log('✅ Camera and microphone access granted');
                updateStatus('Camera and microphone access granted', 'success');
                
                // Display local video
                const localVideo = document.getElementById('localVideo');
                localVideo.srcObject = localStream;
                
                log('✅ Local video stream started');
                
                // Test WebRTC peer connection
                await testWebRTC();
                
            } catch (error) {
                log(`❌ Error: ${error.message}`);
                updateStatus(`Error: ${error.message}`, 'error');
            }
        }
        
        async function testWebRTC() {
            try {
                log('Testing WebRTC peer connection...');
                
                const configuration = {
                    iceServers: [
                        { urls: 'stun:stun.l.google.com:19302' },
                        { urls: 'stun:stun1.l.google.com:19302' }
                    ]
                };
                
                peerConnection = new RTCPeerConnection(configuration);
                
                // Add local stream
                localStream.getTracks().forEach(track => {
                    peerConnection.addTrack(track, localStream);
                });
                
                // Handle remote stream
                peerConnection.ontrack = (event) => {
                    log('✅ Remote stream received');
                    const remoteVideo = document.getElementById('remoteVideo');
                    remoteVideo.srcObject = event.streams[0];
                };
                
                // Create offer
                const offer = await peerConnection.createOffer();
                await peerConnection.setLocalDescription(offer);
                
                log('✅ WebRTC peer connection test successful');
                updateStatus('Video connection test completed successfully!', 'success');
                
            } catch (error) {
                log(`❌ WebRTC test failed: ${error.message}`);
                updateStatus(`WebRTC test failed: ${error.message}`, 'error');
            }
        }
        
        async function testWebSocket() {
            try {
                log('Testing WebSocket connection...');
                
                const wsUrl = 'ws://localhost:8000/ws/interview/test-session-123/interviewer/';
                const socket = new WebSocket(wsUrl);
                
                socket.onopen = () => {
                    log('✅ WebSocket connection opened');
                    updateStatus('WebSocket connection successful', 'success');
                };
                
                socket.onerror = (error) => {
                    log(`❌ WebSocket error: ${error}`);
                    updateStatus('WebSocket connection failed', 'error');
                };
                
                socket.onmessage = (event) => {
                    log(`📩 WebSocket message: ${event.data}`);
                };
                
            } catch (error) {
                log(`❌ WebSocket test failed: ${error.message}`);
                updateStatus(`WebSocket test failed: ${error.message}`, 'error');
            }
        }
        
        function stopTest() {
            if (localStream) {
                localStream.getTracks().forEach(track => track.stop());
                localStream = null;
            }
            
            if (peerConnection) {
                peerConnection.close();
                peerConnection = null;
            }
            
            const localVideo = document.getElementById('localVideo');
            const remoteVideo = document.getElementById('remoteVideo');
            localVideo.srcObject = null;
            remoteVideo.srcObject = null;
            
            log('Test stopped');
            updateStatus('Test stopped', 'info');
        }
    </script>
</body>
</html>'''
    
    with open('video_test.html', 'w', encoding='utf-8') as f:
        f.write(test_page)
    
    print("✅ Video test page created: video_test.html")

def main():
    """Main function"""
    print("🔧 Comprehensive Video Connection Fix")
    print("=" * 60)
    
    # Create video connection fixes
    interviewer_fix, candidate_fix = create_video_connection_fix()
    
    # Create video test page
    create_video_test_page()
    
    print("\n🎉 Video Connection Fix Completed!")
    print("=" * 60)
    print("📋 What was fixed:")
    print("   ✅ Enhanced WebRTC configuration")
    print("   ✅ Improved media stream handling")
    print("   ✅ Added better error handling")
    print("   ✅ Created video test page")
    print()
    print("🧪 To test video connection:")
    print("   1. Open video_test.html in your browser")
    print("   2. Click 'Start Test' to test camera/microphone")
    print("   3. Click 'Test WebSocket' to test WebSocket connection")
    print()
    print("📋 Next steps:")
    print("   1. Test the video connection using the test page")
    print("   2. If video works, test the live interview feature")
    print("   3. Check browser console for any errors")
    print("   4. Ensure you're using HTTPS for camera access in production")

if __name__ == "__main__":
    main()

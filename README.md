# FaceDInterview Platform

A comprehensive online assessment and interview platform designed to ensure authentic talent verification and recruitment integrity.

## 🎯 Core Features

### 1. Secure Assessment System
- Anti-proxy proctoring
- Real-time video monitoring
- Tab switching detection
- Automated violation detection
- Four-strike warning system

### 2. Assessment Management
- Custom exam creation
- Question bank management
- Multiple choice and coding questions
- Automated evaluation
- Comprehensive performance analytics

### 3. Live Interview System
- WebRTC-based video interviews
- Secure WebSocket connections
- HTTPS support for camera/microphone
- End-to-end session recording
- Real-time activity monitoring

### 4. Candidate Assessment Reports
- Detailed performance metrics
- Visual analytics and charts
- Question-by-question analysis
- Automated selection status
- Candidate feedback system

## 🛠️ Technical Stack

- **Backend**: Django, Python
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite, Redis
- **Server**: Nginx with WebSocket support
- **Security**: SSL/TLS encryption
- **Real-time**: WebRTC, WebSocket

## 🚀 Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure environment:
   - Set up SSL certificates for HTTPS
   - Configure Redis for session management
   - Set up Nginx with provided configurations

3. Start the server:
   ```bash
   python manage.py runserver
   ```

4. Access the platform:
   - Main platform: https://facedinterview.com
   - Support portal: https://facedinterview.com/support/

## 💡 Key Components

- **Assessment Engine**: Handles exam creation and evaluation
- **Proctoring System**: Monitors candidate activity
- **Video Integration**: Manages live interviews
- **Support System**: Handles user tickets and queries
- **Report Generation**: Creates detailed assessment reports

## 📋 Documentation

Refer to the following documentation files for specific components:
- `ASSESSMENT_REPORT_README.md`: Assessment reporting system
- `VIDEO_DETECTION_INTEGRATION.md`: Video monitoring system
- `STATIC_FILES_DEPLOYMENT_GUIDE.md`: Static file management
- `SUPPORT_TICKETS_CHAT_FIX.md`: Support system guide

## 🔒 Security Features

- Real-time video monitoring
- Anti-proxy measures
- Session recording
- Activity logging
- Secure file handling
- SSL/TLS encryption

## 👥 Support

For support queries:
1. Access support portal at /support/
2. Log in with support credentials
3. Create or view tickets
4. Use live chat feature for immediate assistance

## License

Copyright © 2025 FaceDInterview. All Rights Reserved.
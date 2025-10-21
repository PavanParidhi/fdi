# Compiler Service VM Deployment Guide

This guide helps you deploy the compiler service in a VM environment and fix connection issues.

## Problem Description

When running the assessment platform in a VM, you may encounter the error:
```
Error: Connection to the execution server failed. Please check your network connection or try again later.
```

This happens because the frontend is trying to connect to `http://127.0.0.1:3001` (localhost), but in a VM environment, the compiler service might be running on a different IP address.

## Solution

### 1. Quick Fix (Recommended)

**For Windows VM:**
```cmd
cd compiler_service
start-vm.bat
```

**For Linux VM:**
```bash
cd compiler_service
chmod +x start-vm.sh
./start-vm.sh
```

This script will:
- Detect your VM's IP address
- Configure the compiler service to listen on all interfaces
- Set up the correct backend URL
- Start all required services

### 2. Manual Setup

#### Step 1: Get Your VM's IP Address

**Windows:**
```cmd
ipconfig | findstr IPv4
```

**Linux:**
```bash
hostname -I
```

#### Step 2: Configure the Compiler Service

1. Navigate to the compiler_service directory:
   ```bash
   cd compiler_service
   ```

2. Create a `.env` file:
   ```bash
   echo "HOST=0.0.0.0" > .env
   echo "PORT=3001" >> .env
   echo "COMPILER_BACKEND_URL=http://YOUR_VM_IP:3001" >> .env
   ```

3. Start the services:
   ```bash
   docker-compose up -d
   ```

#### Step 3: Configure the Frontend

You have several options to set the correct backend URL:

**Option A: Set in Django Settings**
Add to your Django settings:
```python
COMPILER_BACKEND_URL = 'http://YOUR_VM_IP:3001'
```

**Option B: Set in Template Context**
Pass the URL from your Django view:
```python
def your_view(request):
    context = {
        'compiler_backend_url': 'http://YOUR_VM_IP:3001',
        # ... other context
    }
    return render(request, 'your_template.html', context)
```

**Option C: Set in Browser Console**
Open browser developer tools and run:
```javascript
window.COMPILER_BACKEND_URL = 'http://YOUR_VM_IP:3001';
```

### 3. Verify the Setup

1. Check if the compiler service is running:
   ```bash
   curl http://YOUR_VM_IP:3001/schema
   ```

2. Open browser developer tools and check the console for:
   ```
   🔧 Compiler Backend Configuration:
      Backend URL: http://YOUR_VM_IP:3001
   ```

3. Try running a simple program in the assessment interface.

## Troubleshooting

### Connection Refused Error

If you still get connection refused:

1. **Check if Docker is running:**
   ```bash
   docker info
   ```

2. **Check if services are running:**
   ```bash
   docker-compose ps
   ```

3. **Check service logs:**
   ```bash
   docker-compose logs server
   ```

4. **Verify port is accessible:**
   ```bash
   netstat -tlnp | grep 3001
   ```

### Firewall Issues

If you're behind a firewall:

1. **Open port 3001:**
   ```bash
   # Ubuntu/Debian
   sudo ufw allow 3001
   
   # CentOS/RHEL
   sudo firewall-cmd --permanent --add-port=3001/tcp
   sudo firewall-cmd --reload
   ```

2. **For Windows VM:**
   - Open Windows Defender Firewall
   - Add an inbound rule for port 3001

### Docker Issues

If Docker containers fail to start:

1. **Check Docker daemon:**
   ```bash
   sudo systemctl status docker
   ```

2. **Restart Docker:**
   ```bash
   sudo systemctl restart docker
   ```

3. **Clean up and rebuild:**
   ```bash
   docker-compose down
   docker-compose build --no-cache
   docker-compose up -d
   ```

## Environment Variables

The following environment variables can be configured:

- `HOST`: Host to bind to (default: 0.0.0.0)
- `PORT`: Port to listen on (default: 3001)
- `COMPILER_BACKEND_URL`: Full URL for the compiler service

## Network Configuration

For production deployments, consider:

1. **Using a reverse proxy** (nginx, Apache)
2. **Setting up SSL/TLS** for secure connections
3. **Restricting CORS origins** in the compiler service
4. **Using environment-specific configuration**

## Support

If you continue to have issues:

1. Check the browser console for detailed error messages
2. Verify network connectivity between frontend and backend
3. Ensure all required Docker containers are running
4. Check firewall and network configuration

The enhanced error messages in the console will provide specific guidance for your situation.

# VM Compiler Service Deployment Guide

This guide helps you deploy the compiler service on your VM for external access.

## Quick Start

### For Linux/Unix VMs:
```bash
cd compiler_service
chmod +x deploy-vm.sh
./deploy-vm.sh
```

### For Windows VMs:
```cmd
cd compiler_service
deploy-vm.bat
```

## Manual Deployment Steps

### 1. Prerequisites
- Docker and Docker Compose installed
- Port 3001 available and accessible
- Firewall configured to allow port 3001

### 2. Deploy the Compiler Service

1. **Navigate to the compiler service directory:**
   ```bash
   cd compiler_service
   ```

2. **Create environment configuration:**
   ```bash
   # Replace YOUR_VM_IP with your actual VM IP
   echo "HOST=0.0.0.0" > .env
   echo "PORT=3001" >> .env
   echo "COMPILER_BACKEND_URL=http://YOUR_VM_IP:3001" >> .env
   echo "NODE_ENV=production" >> .env
   ```

3. **Deploy the service:**
   ```bash
   docker-compose down  # Stop any existing containers
   docker-compose build --no-cache  # Build fresh images
   docker-compose up -d  # Start in detached mode
   ```

4. **Verify deployment:**
   ```bash
   # Check if service is running
   curl http://localhost:3001/health
   curl http://YOUR_VM_IP:3001/health
   
   # Check Docker containers
   docker-compose ps
   ```

### 3. Configure Firewall

#### Ubuntu/Debian:
```bash
sudo ufw allow 3001
sudo ufw reload
```

#### CentOS/RHEL:
```bash
sudo firewall-cmd --permanent --add-port=3001/tcp
sudo firewall-cmd --reload
```

#### Windows:
- Open Windows Defender Firewall
- Add inbound rule for port 3001 (TCP)
- Allow the connection

### 4. Update Django Configuration

The Django settings have been updated to use the correct compiler backend URL. Make sure your `employer_project/settings.py` contains:

```python
# Compiler service configuration
COMPILER_BACKEND_URL = 'http://facedinterview.com:3001'
```

### 5. Test the Complete System

1. **Test compiler service directly:**
   ```bash
   curl http://facedinterview.com:3001/health
   curl http://facedinterview.com:3001/schema
   ```

2. **Test from browser:**
   - Open the assessment page
   - Open browser developer tools (F12)
   - Check the console for connectivity test results
   - Try running a simple Python program

## Troubleshooting

### Connection Refused Error
- **Check if Docker is running:** `docker info`
- **Check if containers are running:** `docker-compose ps`
- **Check service logs:** `docker-compose logs server`
- **Verify port binding:** `netstat -tlnp | grep 3001`

### CORS Errors
- The compiler service is configured to allow all origins
- Check browser console for specific CORS error messages
- Ensure the frontend is using the correct backend URL

### Firewall Issues
- Verify port 3001 is open in firewall
- Test connectivity from external machine: `telnet YOUR_VM_IP 3001`
- Check if VM provider blocks the port

### Docker Issues
- **Restart Docker:** `sudo systemctl restart docker` (Linux) or restart Docker Desktop (Windows)
- **Clean rebuild:** `docker-compose down && docker-compose build --no-cache && docker-compose up -d`
- **Check Docker logs:** `docker-compose logs`

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `HOST` | Host to bind to | `0.0.0.0` |
| `PORT` | Port to listen on | `3001` |
| `COMPILER_BACKEND_URL` | Full URL for the compiler service | `http://YOUR_VM_IP:3001` |
| `NODE_ENV` | Node.js environment | `production` |

## Network Configuration

The compiler service is configured to:
- Bind to all interfaces (`0.0.0.0:3001`) for external access
- Use HTTP protocol (not HTTPS) for simplicity
- Allow CORS requests from any origin
- Include health checks for monitoring

## Monitoring

### Health Check Endpoint
```bash
curl http://YOUR_VM_IP:3001/health
```

### Container Status
```bash
docker-compose ps
docker-compose logs -f server
```

### Port Status
```bash
netstat -tlnp | grep 3001
```

## Security Considerations

For production deployments, consider:
1. **Restrict CORS origins** to specific domains
2. **Use HTTPS** with proper SSL certificates
3. **Implement authentication** for the compiler service
4. **Set up monitoring** and logging
5. **Use a reverse proxy** (nginx, Apache) for better security

## Support

If you encounter issues:
1. Check the browser console for detailed error messages
2. Verify network connectivity between frontend and backend
3. Ensure all required Docker containers are running
4. Check firewall and network configuration
5. Review the Docker logs for any errors

The enhanced error messages in the console will provide specific guidance for your situation.

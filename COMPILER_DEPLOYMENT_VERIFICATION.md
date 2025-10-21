# Compiler Service Deployment Verification Guide

## Current Status: ❌ Service Not Accessible

The compiler service is not yet accessible at `http://facedinterview.com:3001`. This guide will help you complete the deployment.

## Step-by-Step Verification Process

### 1. Check if you've deployed on the VM server

**IMPORTANT:** The compiler service must be running on the VM server (facedinterview.com), not on your local machine.

**On your VM server (facedinterview.com), run:**
```bash
# Check if Docker is running
docker info

# Check if compiler service containers are running
docker ps | grep compiler

# Check if port 3001 is listening
netstat -tlnp | grep 3001
```

### 2. Deploy the compiler service on VM server

If the service is not running, deploy it:

**Option A: Using deployment script**
```bash
cd /path/to/your/project/compiler_service
chmod +x deploy-vm.sh
./deploy-vm.sh
```

**Option B: Manual deployment**
```bash
cd /path/to/your/project/compiler_service

# Create environment file
cat > .env << EOF
HOST=0.0.0.0
PORT=3001
COMPILER_BACKEND_URL=http://facedinterview.com:3001
NODE_ENV=production
EOF

# Deploy
docker-compose down
docker-compose build --no-cache
docker-compose up -d

# Verify locally on VM
curl http://localhost:3001/health
```

### 3. Configure firewall on VM server

**Ubuntu/Debian:**
```bash
sudo ufw allow 3001
sudo ufw reload
sudo ufw status
```

**CentOS/RHEL:**
```bash
sudo firewall-cmd --permanent --add-port=3001/tcp
sudo firewall-cmd --reload
sudo firewall-cmd --list-ports
```

**Windows Server:**
- Open Windows Defender Firewall
- Add inbound rule for port 3001 (TCP)
- Allow the connection

### 4. Check VM provider settings

If using cloud VM (AWS, Azure, GCP, etc.):

**AWS EC2:**
- Check Security Groups
- Ensure port 3001 is open for inbound traffic
- Source: 0.0.0.0/0 (or your specific IP range)

**Azure VM:**
- Check Network Security Groups
- Add inbound rule for port 3001
- Source: Any

**Google Cloud:**
- Check Firewall rules
- Create rule for port 3001
- Source IP ranges: 0.0.0.0/0

### 5. Test connectivity

**From VM server (internal test):**
```bash
curl http://localhost:3001/health
curl http://127.0.0.1:3001/health
```

**From external machine (external test):**
```bash
curl http://facedinterview.com:3001/health
telnet facedinterview.com 3001
```

### 6. Troubleshooting common issues

**Issue: Connection refused**
- Service not running on VM
- Firewall blocking port 3001
- VM provider blocking port

**Issue: Timeout**
- Network connectivity issues
- VM provider security groups
- DNS resolution problems

**Issue: CORS errors**
- Service running but CORS misconfigured
- Check browser console for specific errors

## Expected Results

After successful deployment, you should see:

**Health check response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-01-23T...",
  "uptime": 123.456,
  "environment": {
    "node_version": "v18.20.8",
    "platform": "linux",
    "host": "0.0.0.0",
    "port": 3001
  },
  "services": {
    "compiler_service": "running",
    "docker_containers": "checking..."
  }
}
```

**Schema endpoint response:**
```json
{
  "table_name": {
    "columns": [
      {"name": "id", "type": "INTEGER"},
      {"name": "name", "type": "TEXT"}
    ]
  }
}
```

## Verification Checklist

- [ ] Compiler service deployed on VM server
- [ ] Docker containers running (`docker ps`)
- [ ] Port 3001 listening (`netstat -tlnp | grep 3001`)
- [ ] Firewall configured (port 3001 open)
- [ ] VM provider security groups configured
- [ ] Internal test passes (`curl http://localhost:3001/health`)
- [ ] External test passes (`curl http://facedinterview.com:3001/health`)
- [ ] Browser console shows successful connectivity test

## Next Steps

1. **Deploy on VM server** using the instructions above
2. **Configure firewall** and VM provider settings
3. **Test connectivity** from external machine
4. **Verify in browser** - check console for connectivity test results
5. **Run a test program** in the assessment interface

## Support Commands

**Check service status:**
```bash
docker-compose ps
docker-compose logs server
```

**Restart service:**
```bash
docker-compose restart server
```

**Full redeploy:**
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

**Check port status:**
```bash
netstat -tlnp | grep 3001
ss -tlnp | grep 3001
```

Once you complete these steps on your VM server, the compiler service should be accessible and the connection errors will be resolved.

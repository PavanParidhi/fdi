# WebSocket Fix Guide for FaceDInterview

## Problem Analysis
The WebSocket connections are failing with 404 errors because:
1. ✅ Django server is working correctly (direct connection works)
2. ❌ Nginx is not properly configured for WebSocket upgrades
3. ❌ HTTP to HTTPS redirects are breaking WebSocket connections

## Solution Steps

### 1. ✅ Django Server Configuration (COMPLETED)
- WebSocket routing is properly configured
- Consumer is handling connections correctly
- Health check endpoint is working

### 2. 🔧 Nginx Configuration Fix

#### Step 1: Deploy the nginx configuration
```bash
# Copy the configuration file to nginx sites
sudo cp nginx-websocket-fix.conf /etc/nginx/sites-available/facedinterview

# Create symlink to enable the site
sudo ln -s /etc/nginx/sites-available/facedinterview /etc/nginx/sites-enabled/

# Test the configuration
sudo nginx -t

# Reload nginx
sudo systemctl reload nginx
```

#### Step 2: Update the configuration paths
Edit `/etc/nginx/sites-available/facedinterview` and update:
- `ssl_certificate` path to your actual certificate
- `ssl_certificate_key` path to your actual private key
- `/path/to/your/project/staticfiles/` to your actual static files path

### 3. 🧪 Testing the Fix

#### Test 1: Direct WebSocket Connection
```bash
python test_websocket_comprehensive.py
```
Expected: ✅ Direct WebSocket connection should work

#### Test 2: Nginx WebSocket Connection
```bash
# Test through nginx (HTTPS)
curl -I https://facedinterview.com/ws-health/
```
Expected: ✅ Should return 200 OK

#### Test 3: Live Interview Test
1. Open https://facedinterview.com/live-interview/?token=YOUR_TOKEN
2. Check browser console for WebSocket connection errors
3. Expected: ✅ No 404 errors, WebSocket should connect

### 4. 🔍 Troubleshooting

#### If WebSocket still fails:

1. **Check nginx error logs:**
   ```bash
   sudo tail -f /var/log/nginx/facedinterview_error.log
   ```

2. **Check nginx access logs:**
   ```bash
   sudo tail -f /var/log/nginx/facedinterview_access.log
   ```

3. **Verify nginx configuration:**
   ```bash
   sudo nginx -t
   ```

4. **Check if Django server is running:**
   ```bash
   curl http://localhost:8000/ws-health/
   ```

#### Common Issues:

1. **SSL Certificate Issues:**
   - Make sure SSL certificates are valid
   - Check certificate paths in nginx config

2. **Permission Issues:**
   - Make sure nginx can read the static files
   - Check file permissions

3. **Port Issues:**
   - Make sure Django server is running on port 8000
   - Check if port 8000 is accessible

### 5. 📋 Configuration Files

#### nginx-websocket-fix.conf
- Complete nginx configuration with WebSocket support
- Handles both HTTP and HTTPS
- Proper WebSocket upgrade headers

#### test_websocket_comprehensive.py
- Comprehensive test script
- Tests both direct and nginx connections
- Provides detailed error reporting

### 6. 🚀 Quick Fix Commands

```bash
# 1. Deploy nginx configuration
sudo cp nginx-websocket-fix.conf /etc/nginx/sites-available/facedinterview
sudo ln -s /etc/nginx/sites-available/facedinterview /etc/nginx/sites-enabled/

# 2. Test configuration
sudo nginx -t

# 3. Reload nginx
sudo systemctl reload nginx

# 4. Test WebSocket
python test_websocket_comprehensive.py
```

### 7. ✅ Expected Results

After applying the fix:
- ✅ WebSocket connections work through nginx
- ✅ Live interview feature works correctly
- ✅ No more 404 errors for WebSocket endpoints
- ✅ Real-time communication works

## Notes

- The Django server is already working correctly
- The issue is purely with nginx configuration
- WebSocket upgrades require specific nginx headers
- HTTPS redirects can break WebSocket connections if not handled properly

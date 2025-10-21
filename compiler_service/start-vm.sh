#!/bin/bash

# Compiler Service VM Startup Script
# This script helps start the compiler service in a VM environment

set -e

echo "🚀 Starting Compiler Service in VM Environment"
echo "=============================================="

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Check if docker-compose is available
if ! command -v docker-compose > /dev/null 2>&1; then
    echo "❌ docker-compose is not installed. Please install docker-compose first."
    exit 1
fi

# Get the VM's IP address
VM_IP=$(hostname -I | awk '{print $1}')
echo "📍 VM IP Address: $VM_IP"

# Set up environment
export HOST=0.0.0.0
export PORT=3001
export COMPILER_BACKEND_URL="http://$VM_IP:3001"

echo "🌐 Backend URL: $COMPILER_BACKEND_URL"

# Create .env file
cat > .env << EOF
HOST=0.0.0.0
PORT=3001
COMPILER_BACKEND_URL=$COMPILER_BACKEND_URL
EOF

echo "✅ Created .env file"

# Build and start services
echo "🔨 Building Docker images..."
docker-compose build

echo "🚀 Starting services..."
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services to start..."
sleep 10

# Check if the main server is running
if curl -s "http://localhost:3001/schema" > /dev/null; then
    echo "✅ Compiler service is running successfully!"
    echo ""
    echo "📋 Service Information:"
    echo "   Main Service: http://$VM_IP:3001"
    echo "   Schema Endpoint: http://$VM_IP:3001/schema"
    echo "   Execute Endpoint: http://$VM_IP:3001/execute"
    echo ""
    echo "🔧 Frontend Configuration:"
    echo "   Add this to your frontend:"
    echo "   window.COMPILER_BACKEND_URL = '$COMPILER_BACKEND_URL';"
    echo ""
    echo "🧪 Test the service:"
    echo "   curl $COMPILER_BACKEND_URL/schema"
else
    echo "❌ Failed to start compiler service"
    echo "📋 Checking logs..."
    docker-compose logs server
    exit 1
fi

echo ""
echo "🎉 Compiler service is ready for use!"
echo "   Use the backend URL above in your frontend application."

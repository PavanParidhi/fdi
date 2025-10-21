#!/usr/bin/env node

/**
 * Environment setup script for the compiler service
 * This script helps configure the correct backend URL for different deployment environments
 */

const fs = require('fs');
const path = require('path');
const os = require('os');

function getNetworkInterfaces() {
    const interfaces = os.networkInterfaces();
    const addresses = [];
    
    for (const name of Object.keys(interfaces)) {
        for (const iface of interfaces[name]) {
            if (iface.family === 'IPv4' && !iface.internal) {
                addresses.push({
                    name: name,
                    address: iface.address
                });
            }
        }
    }
    
    return addresses;
}

function generateConfig() {
    const networkInterfaces = getNetworkInterfaces();
    const config = {
        development: {
            backendUrl: 'http://127.0.0.1:3001',
            description: 'Local development environment'
        },
        vm: {
            backendUrl: networkInterfaces.length > 0 ? `http://${networkInterfaces[0].address}:3001` : 'http://localhost:3001',
            description: 'VM environment with network interface detection',
            networkInterfaces: networkInterfaces
        },
        docker: {
            backendUrl: 'http://server:3001',
            description: 'Docker container environment'
        },
        production: {
            backendUrl: process.env.COMPILER_BACKEND_URL || 'http://localhost:3001',
            description: 'Production environment (uses COMPILER_BACKEND_URL env var)'
        }
    };
    
    return config;
}

function main() {
    const args = process.argv.slice(2);
    const environment = args[0] || 'vm';
    
    console.log('🔧 Compiler Service Environment Setup');
    console.log('=====================================\n');
    
    const config = generateConfig();
    
    if (!config[environment]) {
        console.error(`❌ Unknown environment: ${environment}`);
        console.log('Available environments:', Object.keys(config).join(', '));
        process.exit(1);
    }
    
    const envConfig = config[environment];
    
    console.log(`📍 Environment: ${environment}`);
    console.log(`📝 Description: ${envConfig.description}`);
    console.log(`🌐 Backend URL: ${envConfig.backendUrl}`);
    
    if (envConfig.networkInterfaces) {
        console.log('\n🔍 Detected Network Interfaces:');
        envConfig.networkInterfaces.forEach(iface => {
            console.log(`   ${iface.name}: ${iface.address}`);
        });
    }
    
    console.log('\n📋 Setup Instructions:');
    console.log('1. Set the backend URL in your frontend application:');
    console.log(`   window.COMPILER_BACKEND_URL = '${envConfig.backendUrl}';`);
    console.log('\n2. Or set it as an environment variable:');
    console.log(`   export COMPILER_BACKEND_URL='${envConfig.backendUrl}'`);
    console.log('\n3. Start the compiler service:');
    console.log('   docker-compose up -d');
    console.log('\n4. Verify the service is running:');
    console.log(`   curl ${envConfig.backendUrl}/schema`);
    
    // Generate a .env file for Docker Compose
    const envContent = `# Compiler Service Configuration
HOST=0.0.0.0
PORT=3001
COMPILER_BACKEND_URL=${envConfig.backendUrl}
`;
    
    const envFile = path.join(__dirname, '.env');
    fs.writeFileSync(envFile, envContent);
    console.log(`\n✅ Generated .env file: ${envFile}`);
    
    // Generate a configuration snippet for the frontend
    const frontendConfig = `// Add this to your frontend application
window.COMPILER_BACKEND_URL = '${envConfig.backendUrl}';
`;
    
    const configFile = path.join(__dirname, 'frontend-config.js');
    fs.writeFileSync(configFile, frontendConfig);
    console.log(`✅ Generated frontend config: ${configFile}`);
    
    console.log('\n🎉 Setup complete! Your compiler service is configured for:', environment);
}

if (require.main === module) {
    main();
}

module.exports = { generateConfig, getNetworkInterfaces };

#!/usr/bin/env node

/**
 * Connection test script for the compiler service
 * This script tests the connection to the compiler service and verifies it's working correctly
 */

const http = require('http');
const https = require('https');

function testConnection(url) {
    return new Promise((resolve, reject) => {
        const isHttps = url.startsWith('https://');
        const client = isHttps ? https : http;
        
        const req = client.get(url, (res) => {
            let data = '';
            res.on('data', chunk => data += chunk);
            res.on('end', () => {
                resolve({
                    status: res.statusCode,
                    headers: res.headers,
                    data: data
                });
            });
        });
        
        req.on('error', reject);
        req.setTimeout(5000, () => {
            req.destroy();
            reject(new Error('Connection timeout'));
        });
    });
}

async function runTests(backendUrl) {
    console.log('🧪 Testing Compiler Service Connection');
    console.log('=====================================');
    console.log(`Backend URL: ${backendUrl}\n`);
    
    const tests = [
        {
            name: 'Schema Endpoint',
            url: `${backendUrl}/schema`,
            expected: 200
        },
        {
            name: 'Root Endpoint',
            url: backendUrl,
            expected: 200
        }
    ];
    
    let passed = 0;
    let failed = 0;
    
    for (const test of tests) {
        try {
            console.log(`🔍 Testing ${test.name}...`);
            const result = await testConnection(test.url);
            
            if (result.status === test.expected) {
                console.log(`✅ ${test.name}: PASSED (Status: ${result.status})`);
                passed++;
            } else {
                console.log(`❌ ${test.name}: FAILED (Expected: ${test.expected}, Got: ${result.status})`);
                failed++;
            }
        } catch (error) {
            console.log(`❌ ${test.name}: ERROR - ${error.message}`);
            failed++;
        }
    }
    
    console.log('\n📊 Test Results:');
    console.log(`   Passed: ${passed}`);
    console.log(`   Failed: ${failed}`);
    console.log(`   Total:  ${passed + failed}`);
    
    if (failed === 0) {
        console.log('\n🎉 All tests passed! The compiler service is working correctly.');
        return true;
    } else {
        console.log('\n⚠️  Some tests failed. Please check the compiler service configuration.');
        return false;
    }
}

async function testCodeExecution(backendUrl) {
    console.log('\n🔬 Testing Code Execution...');
    
    const testCode = {
        language: 'python3',
        code: 'print("Hello from VM!")'
    };
    
    try {
        const response = await fetch(`${backendUrl}/execute`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(testCode)
        });
        
        if (response.ok) {
            const result = await response.json();
            console.log('✅ Code execution test: PASSED');
            console.log(`   Session ID: ${result.sessionId}`);
            return true;
        } else {
            console.log('❌ Code execution test: FAILED');
            console.log(`   Status: ${response.status}`);
            const error = await response.text();
            console.log(`   Error: ${error}`);
            return false;
        }
    } catch (error) {
        console.log('❌ Code execution test: ERROR');
        console.log(`   Error: ${error.message}`);
        return false;
    }
}

async function main() {
    const args = process.argv.slice(2);
    const backendUrl = args[0] || 'http://127.0.0.1:3001';
    
    try {
        const connectionOk = await runTests(backendUrl);
        
        if (connectionOk) {
            // Only test code execution if basic connection works
            const executionOk = await testCodeExecution(backendUrl);
            
            if (executionOk) {
                console.log('\n🎯 The compiler service is fully functional!');
                console.log('   You can now use it in your assessment platform.');
            }
        }
        
        console.log('\n📋 Next Steps:');
        console.log('1. Set the backend URL in your frontend:');
        console.log(`   window.COMPILER_BACKEND_URL = '${backendUrl}';`);
        console.log('2. Or configure it in your Django settings/template context');
        console.log('3. Test the assessment platform');
        
    } catch (error) {
        console.error('❌ Test failed with error:', error.message);
        process.exit(1);
    }
}

if (require.main === module) {
    main();
}

module.exports = { testConnection, runTests, testCodeExecution };

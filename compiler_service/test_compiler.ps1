# Test script for compiler service
Write-Host "🧪 Testing Compiler Service" -ForegroundColor Green
Write-Host "=========================" -ForegroundColor Green

# Test 1: Schema endpoint
Write-Host "`n🔍 Testing Schema Endpoint..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://172.23.160.1:3001/schema" -Method Get
    Write-Host "✅ Schema endpoint: PASSED" -ForegroundColor Green
    Write-Host "   Tables found: $($response.PSObject.Properties.Count)"
} catch {
    Write-Host "❌ Schema endpoint: FAILED - $($_.Exception.Message)" -ForegroundColor Red
}

# Test 2: Python execution
Write-Host "`n🐍 Testing Python Execution..." -ForegroundColor Yellow
$pythonCode = @{
    language = "python3"
    code = "print('Hello from VM Compiler!')"
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "http://172.23.160.1:3001/execute" -Method Post -Body $pythonCode -ContentType "application/json"
    Write-Host "✅ Python execution: PASSED" -ForegroundColor Green
    Write-Host "   Session ID: $($response.sessionId)"
} catch {
    Write-Host "❌ Python execution: FAILED - $($_.Exception.Message)" -ForegroundColor Red
}

# Test 3: JavaScript execution
Write-Host "`n🟨 Testing JavaScript Execution..." -ForegroundColor Yellow
$jsCode = @{
    language = "javascript"
    code = "console.log('JavaScript works in VM!');"
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "http://172.23.160.1:3001/execute" -Method Post -Body $jsCode -ContentType "application/json"
    Write-Host "✅ JavaScript execution: PASSED" -ForegroundColor Green
    Write-Host "   Session ID: $($response.sessionId)"
} catch {
    Write-Host "❌ JavaScript execution: FAILED - $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`n🎉 Compiler service testing completed!" -ForegroundColor Green
Write-Host "Backend URL: http://172.23.160.1:3001" -ForegroundColor Cyan

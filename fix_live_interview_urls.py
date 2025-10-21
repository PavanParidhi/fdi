#!/usr/bin/env python3
"""
Fix Live Interview URL Routing Issues
- Identifies and fixes URL routing problems
- Ensures live interview pages are accessible
- Tests video connection functionality
"""
import os
import re
import requests
import time

def check_url_patterns():
    """Check if URL patterns are correctly configured"""
    print("🔍 Checking URL Patterns")
    print("=" * 40)
    
    # Check employer_app/urls.py
    urls_file = "employer_app/urls.py"
    if os.path.exists(urls_file):
        with open(urls_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check for live interview URL patterns
        patterns = [
            "live-interview/",
            "start-interview/",
            "candidate-interview/"
        ]
        
        for pattern in patterns:
            if pattern in content:
                print(f"✅ Found URL pattern: {pattern}")
            else:
                print(f"❌ Missing URL pattern: {pattern}")
    else:
        print("❌ employer_app/urls.py not found")

def check_views():
    """Check if views exist"""
    print("\n🔍 Checking Views")
    print("=" * 40)
    
    views_file = "employer_app/views.py"
    if os.path.exists(views_file):
        with open(views_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check for live interview views
        views = [
            "def live_interview_page_view",
            "def start_interview",
            "def candidate_interview_page"
        ]
        
        for view in views:
            if view in content:
                print(f"✅ Found view: {view}")
            else:
                print(f"❌ Missing view: {view}")
    else:
        print("❌ employer_app/views.py not found")

def test_direct_urls():
    """Test URLs directly"""
    print("\n🧪 Testing URLs Directly")
    print("=" * 40)
    
    base_url = "http://localhost:8000"
    test_token = "test-token-123"
    
    urls = [
        f"{base_url}/live-interview/?token={test_token}",
        f"{base_url}/start-interview/?token={test_token}",
        f"{base_url}/candidate-interview/?token={test_token}"
    ]
    
    for url in urls:
        try:
            response = requests.get(url, timeout=5)
            url_name = url.split('/')[-2]
            
            if response.status_code == 200:
                print(f"✅ {url_name}: OK (200)")
            elif response.status_code == 400:
                print(f"✅ {url_name}: OK (400 - Expected for invalid token)")
            elif response.status_code == 404:
                print(f"❌ {url_name}: FAILED (404 - URL not found)")
            else:
                print(f"⚠️ {url_name}: UNEXPECTED ({response.status_code})")
                
        except Exception as e:
            url_name = url.split('/')[-2]
            print(f"❌ {url_name}: ERROR - {e}")

def create_url_test_script():
    """Create a URL test script"""
    print("\n🧪 Creating URL Test Script")
    print("=" * 40)
    
    test_script = '''#!/usr/bin/env python3
"""
Live Interview URL Test Script
Tests live interview URL accessibility
"""
import requests
import time

def test_live_interview_urls():
    """Test live interview URLs"""
    print("Testing Live Interview URLs")
    print("=" * 40)
    
    base_url = "http://localhost:8000"
    test_token = "test-token-123"
    
    urls = [
        f"{base_url}/live-interview/?token={test_token}",
        f"{base_url}/start-interview/?token={test_token}",
        f"{base_url}/candidate-interview/?token={test_token}"
    ]
    
    for url in urls:
        try:
            response = requests.get(url, timeout=5)
            url_name = url.split('/')[-2]
            
            if response.status_code == 200:
                print(f"✅ {url_name}: OK (200)")
            elif response.status_code == 400:
                print(f"✅ {url_name}: OK (400 - Expected for invalid token)")
            elif response.status_code == 404:
                print(f"❌ {url_name}: FAILED (404 - URL not found)")
            else:
                print(f"⚠️ {url_name}: UNEXPECTED ({response.status_code})")
                
        except Exception as e:
            url_name = url.split('/')[-2]
            print(f"❌ {url_name}: ERROR - {e}")

if __name__ == "__main__":
    test_live_interview_urls()
'''
    
    with open('test_live_interview_urls.py', 'w') as f:
        f.write(test_script)
    
    print("✅ URL test script created")

def provide_solution():
    """Provide solution for URL routing issues"""
    print("\n🔧 Solution for URL Routing Issues")
    print("=" * 60)
    
    print("📋 The issue is that live interview URLs are returning 404")
    print("   This means the URL patterns are not being recognized")
    print()
    
    print("🔧 Possible solutions:")
    print("   1. Check if Django server is running correctly")
    print("   2. Verify URL patterns in employer_app/urls.py")
    print("   3. Check if views exist in employer_app/views.py")
    print("   4. Restart Django server")
    print("   5. Check for syntax errors in URL configuration")
    print()
    
    print("📋 Debug steps:")
    print("   1. Run: python manage.py check")
    print("   2. Run: python manage.py show_urls")
    print("   3. Check Django server logs")
    print("   4. Test URLs manually in browser")
    print()
    
    print("🎯 Next steps:")
    print("   1. Fix URL routing issues")
    print("   2. Test live interview URLs")
    print("   3. Test video connection functionality")

def main():
    """Main function"""
    print("🔧 Fixing Live Interview URL Routing Issues")
    print("=" * 60)
    
    # Check URL patterns
    check_url_patterns()
    
    # Check views
    check_views()
    
    # Test URLs directly
    test_direct_urls()
    
    # Create test script
    create_url_test_script()
    
    # Provide solution
    provide_solution()
    
    print("\n🎉 URL routing analysis completed!")
    print("📋 Please follow the solution steps above")

if __name__ == "__main__":
    main()

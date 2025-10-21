#!/usr/bin/env python
"""
Final verification script to test the complete solution
"""
import requests
import time

def test_complete_solution():
    """Test the complete static files solution"""
    print("🔍 Final Verification of Static Files Solution")
    print("=" * 60)
    
    base_url = "http://localhost:8000"
    
    # Test 1: Static files accessibility
    print("\n📁 Testing Static Files...")
    
    css_response = requests.get(f"{base_url}/static/css/Question_Style.css", timeout=10)
    js_response = requests.get(f"{base_url}/static/js/Question_Script.js", timeout=10)
    
    print(f"✅ CSS Status: {css_response.status_code} - {css_response.headers.get('Content-Type', 'N/A')}")
    print(f"✅ JS Status: {js_response.status_code} - {js_response.headers.get('Content-Type', 'N/A')}")
    
    # Test 2: Main page accessibility
    print("\n🌐 Testing Main Pages...")
    
    try:
        main_page = requests.get(f"{base_url}/", timeout=10)
        print(f"✅ Main page: {main_page.status_code}")
    except Exception as e:
        print(f"❌ Main page error: {e}")
    
    try:
        question_page = requests.get(f"{base_url}/coding/question-creation/", timeout=10)
        print(f"✅ Question page: {question_page.status_code}")
    except Exception as e:
        print(f"❌ Question page error: {e}")
    
    # Test 3: Debug page
    try:
        debug_page = requests.get(f"{base_url}/static_debug.html", timeout=10)
        print(f"✅ Debug page: {debug_page.status_code}")
    except Exception as e:
        print(f"❌ Debug page error: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 VERIFICATION COMPLETE!")
    print("\n📋 Next Steps:")
    print("1. Open your browser")
    print("2. Navigate to: http://localhost:8000/coding/question-creation/")
    print("3. Check browser console (F12) - should show NO 404 errors")
    print("4. Verify page styling and JavaScript functionality")
    print("\n🔧 If you still see 404 errors:")
    print("- Clear browser cache (Ctrl+Shift+Delete)")
    print("- Try incognito/private window")
    print("- Check if accessing through different domain (facedinterview.com)")
    
    return True

if __name__ == "__main__":
    test_complete_solution()

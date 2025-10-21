#!/usr/bin/env python
"""
Test the Question_Coding.html page specifically
"""
import requests
import re

def test_question_page():
    """Test the Question_Coding.html page and its static files"""
    print("🔍 Testing Question_Coding.html Page")
    print("=" * 50)
    
    base_url = "http://localhost:8000"
    
    # Test the question creation page
    try:
        response = requests.get(f"{base_url}/coding/question-creation/", timeout=10)
        print(f"✅ Question page status: {response.status_code}")
        
        if response.status_code == 200:
            # Check if the page contains the expected content
            content = response.text
            
            # Check for CSS reference
            if 'Question_Style.css' in content:
                print("✅ CSS file referenced in page")
            else:
                print("❌ CSS file NOT referenced in page")
            
            # Check for JS reference
            if 'Question_Script.js' in content:
                print("✅ JS file referenced in page")
            else:
                print("❌ JS file NOT referenced in page")
            
            # Check for static template tags
            if '{% static' in content:
                print("⚠️ Template tags not rendered - this might be the issue!")
            else:
                print("✅ Template tags rendered correctly")
                
        else:
            print(f"❌ Page not accessible: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error accessing page: {e}")
    
    # Test static files directly
    print("\n📁 Testing Static Files...")
    
    try:
        css_response = requests.get(f"{base_url}/static/css/Question_Style.css", timeout=5)
        print(f"✅ CSS file: {css_response.status_code}")
    except Exception as e:
        print(f"❌ CSS error: {e}")
    
    try:
        js_response = requests.get(f"{base_url}/static/js/Question_Script.js", timeout=5)
        print(f"✅ JS file: {js_response.status_code}")
    except Exception as e:
        print(f"❌ JS error: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 Next Steps:")
    print("1. Open browser to: http://localhost:8000/coding/question-creation/")
    print("2. Check browser console (F12) for errors")
    print("3. Verify page styling and functionality")

if __name__ == "__main__":
    test_question_page()

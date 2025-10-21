#!/usr/bin/env python
"""
Diagnostic script to check static file configuration and serving
"""
import os
import sys
import django
from pathlib import Path
import requests

# Add the project directory to Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

# Set Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.conf import settings
from django.template.loader import render_to_string
from django.template import Context, Template

def check_static_configuration():
    """Check Django static files configuration"""
    print("🔍 Checking Django Static Files Configuration...")
    print(f"STATIC_URL: {settings.STATIC_URL}")
    print(f"STATIC_ROOT: {settings.STATIC_ROOT}")
    print(f"STATICFILES_DIRS: {settings.STATICFILES_DIRS}")
    print(f"STATICFILES_STORAGE: {settings.STATICFILES_STORAGE}")
    
    # Check if static files exist
    css_path = BASE_DIR / "static" / "css" / "Question_Style.css"
    js_path = BASE_DIR / "static" / "js" / "Question_Script.js"
    
    print(f"\n📁 Source Files:")
    print(f"CSS exists: {css_path.exists()} - {css_path}")
    print(f"JS exists: {js_path.exists()} - {js_path}")
    
    # Check staticfiles directory
    css_staticfiles_path = BASE_DIR / "staticfiles" / "css" / "Question_Style.css"
    js_staticfiles_path = BASE_DIR / "staticfiles" / "js" / "Question_Script.js"
    
    print(f"\n📁 Collected Files:")
    print(f"CSS exists: {css_staticfiles_path.exists()} - {css_staticfiles_path}")
    print(f"JS exists: {js_staticfiles_path.exists()} - {js_staticfiles_path}")

def test_static_url_generation():
    """Test Django static URL generation"""
    print("\n🔗 Testing Static URL Generation...")
    
    # Test static URL generation
    template = Template("{% load static %}{% static 'css/Question_Style.css' %}")
    css_url = template.render(Context())
    print(f"Generated CSS URL: {css_url}")
    
    template = Template("{% load static %}{% static 'js/Question_Script.js' %}")
    js_url = template.render(Context())
    print(f"Generated JS URL: {js_url}")

def test_static_file_serving():
    """Test if static files are accessible via HTTP"""
    print("\n🌐 Testing Static File Serving...")
    
    base_urls = [
        "http://localhost:8000",
        "http://127.0.0.1:8000"
    ]
    
    for base_url in base_urls:
        print(f"\nTesting {base_url}:")
        try:
            # Test CSS
            css_url = f"{base_url}/static/css/Question_Style.css"
            response = requests.get(css_url, timeout=5)
            print(f"  CSS: {response.status_code} - {css_url}")
            
            # Test JS
            js_url = f"{base_url}/static/js/Question_Script.js"
            response = requests.get(js_url, timeout=5)
            print(f"  JS: {response.status_code} - {js_url}")
            
        except requests.exceptions.RequestException as e:
            print(f"  Error: {e}")

def check_middleware():
    """Check if WhiteNoise middleware is properly configured"""
    print("\n⚙️ Checking Middleware Configuration...")
    
    middleware = settings.MIDDLEWARE
    whitenoise_found = False
    
    for i, middleware_class in enumerate(middleware):
        if 'whitenoise' in middleware_class.lower():
            whitenoise_found = True
            print(f"✅ WhiteNoise found at position {i}: {middleware_class}")
        else:
            print(f"  {i}: {middleware_class}")
    
    if not whitenoise_found:
        print("❌ WhiteNoise middleware not found!")
    
    # Check if it's in the right position (after SecurityMiddleware)
    if whitenoise_found:
        security_index = -1
        whitenoise_index = -1
        
        for i, middleware_class in enumerate(middleware):
            if 'SecurityMiddleware' in middleware_class:
                security_index = i
            elif 'whitenoise' in middleware_class.lower():
                whitenoise_index = i
        
        if security_index != -1 and whitenoise_index != -1:
            if whitenoise_index > security_index:
                print("✅ WhiteNoise is correctly positioned after SecurityMiddleware")
            else:
                print("❌ WhiteNoise should be positioned after SecurityMiddleware")

def main():
    print("🚀 Static Files Diagnostic Tool")
    print("=" * 50)
    
    check_static_configuration()
    test_static_url_generation()
    check_middleware()
    test_static_file_serving()
    
    print("\n" + "=" * 50)
    print("✅ Diagnostic complete!")

if __name__ == "__main__":
    main()

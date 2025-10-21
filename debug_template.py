#!/usr/bin/env python
"""
Debug template rendering to see what's happening with static files
"""
import os
import sys
import django
from pathlib import Path

# Add the project directory to Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

# Set Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.template import Template, Context
from django.template.loader import get_template
from django.conf import settings

def debug_template():
    """Debug template rendering"""
    print("🔍 Debugging Template Rendering")
    print("=" * 50)
    
    # Test static URL generation
    print("\n📁 Testing Static URL Generation...")
    
    template = Template("{% load static %}{% static 'css/Question_Style.css' %}")
    css_url = template.render(Context())
    print(f"Generated CSS URL: {css_url}")
    
    template = Template("{% load static %}{% static 'js/Question_Script.js' %}")
    js_url = template.render(Context())
    print(f"Generated JS URL: {js_url}")
    
    # Test the actual template
    print("\n📄 Testing Question_Coding.html Template...")
    
    try:
        template = get_template('coding/Question_Coding.html')
        print(f"✅ Template found: {template}")
        
        # Try to render the template
        context = {
            'employer': None,
            'request': type('obj', (object,), {
                'scheme': 'http',
                'get_host': lambda: 'localhost:8000'
            })()
        }
        
        rendered = template.render(context)
        
        # Check if static files are in the rendered content
        if 'Question_Style.css' in rendered:
            print("✅ CSS file found in rendered template")
        else:
            print("❌ CSS file NOT found in rendered template")
            
        if 'Question_Script.js' in rendered:
            print("✅ JS file found in rendered template")
        else:
            print("❌ JS file NOT found in rendered template")
            
        # Check for static URLs
        if '/static/css/Question_Style.css' in rendered:
            print("✅ Static CSS URL found in rendered template")
        else:
            print("❌ Static CSS URL NOT found in rendered template")
            
        if '/static/js/Question_Script.js' in rendered:
            print("✅ Static JS URL found in rendered template")
        else:
            print("❌ Static JS URL NOT found in rendered template")
            
    except Exception as e:
        print(f"❌ Template error: {e}")
    
    # Check settings
    print(f"\n⚙️ Settings:")
    print(f"STATIC_URL: {settings.STATIC_URL}")
    print(f"STATIC_ROOT: {settings.STATIC_ROOT}")
    print(f"STATICFILES_DIRS: {settings.STATICFILES_DIRS}")

if __name__ == "__main__":
    debug_template()

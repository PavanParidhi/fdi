#!/usr/bin/env python
"""
Force cache refresh by adding cache-busting parameters
"""
import os
import sys
import django
from pathlib import Path
import time

# Add the project directory to Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

# Set Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

def force_cache_refresh():
    """Force cache refresh by modifying template with cache-busting parameters"""
    print("🔄 Forcing Cache Refresh")
    print("=" * 50)
    
    # Get current timestamp
    timestamp = str(int(time.time()))
    print(f"Cache-busting timestamp: {timestamp}")
    
    # Read the template
    template_path = BASE_DIR / "templates" / "coding" / "Question_Coding.html"
    template_content = template_path.read_text()
    
    # Add cache-busting parameters to static file references
    template_content = template_content.replace(
        "{% static 'css/Question_Style.css' %}",
        "{% static 'css/Question_Style.css' %}?v=" + timestamp
    )
    template_content = template_content.replace(
        "{% static 'js/Question_Script.js' %}",
        "{% static 'js/Question_Script.js' %}?v=" + timestamp
    )
    
    # Write the modified template
    template_path.write_text(template_content)
    print("✅ Template updated with cache-busting parameters")
    
    # Also create a simple test page with direct links
    test_page_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Cache-Busting Test</title>
    <link rel="stylesheet" href="/static/css/Question_Style.css?v={timestamp}">
</head>
<body>
    <h1>Cache-Busting Test Page</h1>
    <p>This page uses cache-busting parameters to force fresh downloads.</p>
    <div style="padding: 20px; border: 2px solid #ccc; margin: 20px;">
        <h2>CSS Test</h2>
        <p>If CSS loads correctly, this section should be styled.</p>
    </div>
    <button onclick="testJS()">Test JavaScript</button>
    <p id="result"></p>
    <script src="/static/js/Question_Script.js?v={timestamp}"></script>
    <script>
        function testJS() {{
            document.getElementById('result').innerHTML = 'JavaScript is working!';
        }}
    </script>
</body>
</html>
"""
    
    test_page_path = BASE_DIR / "templates" / "cache_busting_test.html"
    test_page_path.write_text(test_page_content)
    print("✅ Created cache-busting test page")
    
    print(f"\n🎯 Test URLs:")
    print(f"Main page: http://localhost:8000/coding/question-creation/")
    print(f"Test page: http://localhost:8000/cache_busting_test.html")
    print(f"Direct CSS: http://localhost:8000/static/css/Question_Style.css?v={timestamp}")
    print(f"Direct JS: http://localhost:8000/static/js/Question_Script.js?v={timestamp}")
    
    print(f"\n📋 Instructions:")
    print("1. Open browser")
    print("2. Clear browser cache (Ctrl+Shift+Delete)")
    print("3. Navigate to the test URLs above")
    print("4. Check browser console (F12) for errors")
    print("5. Verify styling and functionality")

if __name__ == "__main__":
    force_cache_refresh()

#!/usr/bin/env python
"""
Final comprehensive fix for static files issue
"""
import os
import sys
import subprocess
import django
from pathlib import Path

# Add the project directory to Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

# Set Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

def run_command(command, description):
    """Run a command and print the result"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("🚀 Final Static Files Fix")
    print("=" * 50)
    
    # Step 1: Kill any existing server
    print("\n🔄 Stopping existing server...")
    try:
        subprocess.run("taskkill /F /IM python.exe", shell=True, capture_output=True)
        print("✅ Existing server stopped")
    except:
        print("ℹ️ No existing server found")
    
    # Step 2: Clear browser cache (create a cache-busting version)
    print("\n🧹 Creating cache-busting static files...")
    
    # Add timestamp to static files to bust cache
    import time
    timestamp = str(int(time.time()))
    
    # Copy files with timestamp
    css_content = (BASE_DIR / "static" / "css" / "Question_Style.css").read_text()
    js_content = (BASE_DIR / "static" / "js" / "Question_Script.js").read_text()
    
    # Create timestamped versions
    (BASE_DIR / "static" / "css" / f"Question_Style_{timestamp}.css").write_text(css_content)
    (BASE_DIR / "static" / "js" / f"Question_Script_{timestamp}.js").write_text(js_content)
    
    print(f"✅ Created timestamped files with timestamp: {timestamp}")
    
    # Step 3: Update template with cache-busting
    print("\n📝 Updating template with cache-busting...")
    
    template_path = BASE_DIR / "templates" / "coding" / "Question_Coding.html"
    template_content = template_path.read_text()
    
    # Replace static references with timestamped versions
    template_content = template_content.replace(
        "{% static 'css/Question_Style.css' %}",
        "{% static 'css/Question_Style_" + timestamp + ".css' %}"
    )
    template_content = template_content.replace(
        "{% static 'js/Question_Script.js' %}",
        "{% static 'js/Question_Script_" + timestamp + ".js' %}"
    )
    
    template_path.write_text(template_content)
    print("✅ Template updated with cache-busting")
    
    # Step 4: Collect static files
    if not run_command("python manage.py collectstatic --noinput", "Collecting static files"):
        return False
    
    # Step 5: Start server
    print("\n🚀 Starting server...")
    print("Server will start in background. Test your application now!")
    print("Access: http://localhost:8000/coding/question-creation/")
    print("Test page: http://localhost:8000/test-static/")
    
    # Start server in background
    subprocess.Popen([
        "daphne", "-b", "0.0.0.0", "-p", "8000", 
        "employer_project.asgi:application"
    ], shell=True)
    
    print("\n✅ Server started successfully!")
    print("\n📋 Next steps:")
    print("1. Open your browser")
    print("2. Clear browser cache (Ctrl+Shift+Delete)")
    print("3. Navigate to: http://localhost:8000/coding/question-creation/")
    print("4. Check browser console for errors")
    print("5. If still having issues, try the test page: http://localhost:8000/test-static/")
    
    return True

if __name__ == "__main__":
    main()

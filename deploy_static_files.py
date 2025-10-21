#!/usr/bin/env python
"""
Production deployment script for static files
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
    print("🚀 Production Static Files Deployment")
    print("=" * 50)
    
    # Step 1: Ensure WhiteNoise is installed
    if not run_command("pip install whitenoise==6.6.0", "Installing WhiteNoise"):
        return False
    
    # Step 2: Clear existing staticfiles
    print("\n🧹 Clearing existing staticfiles...")
    import shutil
    staticfiles_dir = BASE_DIR / 'staticfiles'
    if staticfiles_dir.exists():
        shutil.rmtree(staticfiles_dir)
        print("✅ Cleared staticfiles directory")
    
    # Step 3: Collect static files
    if not run_command("python manage.py collectstatic --noinput", "Collecting static files"):
        return False
    
    # Step 4: Verify files exist
    print("\n🔍 Verifying static files...")
    css_path = BASE_DIR / "staticfiles" / "css" / "Question_Style.css"
    js_path = BASE_DIR / "staticfiles" / "js" / "Question_Script.js"
    
    if css_path.exists():
        print(f"✅ CSS file exists: {css_path}")
    else:
        print(f"❌ CSS file missing: {css_path}")
        return False
    
    if js_path.exists():
        print(f"✅ JS file exists: {js_path}")
    else:
        print(f"❌ JS file missing: {js_path}")
        return False
    
    # Step 5: Check file sizes
    css_size = css_path.stat().st_size
    js_size = js_path.stat().st_size
    print(f"📊 CSS file size: {css_size:,} bytes")
    print(f"📊 JS file size: {js_size:,} bytes")
    
    print("\n✅ Static files deployment completed!")
    print("\n📝 Next steps:")
    print("1. Restart your Daphne server")
    print("2. Test the application")
    print("3. Check browser console for any remaining errors")
    
    return True

if __name__ == "__main__":
    main()

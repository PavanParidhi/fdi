#!/usr/bin/env python
"""
Script to collect static files and prepare for ASGI deployment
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
    print("🚀 Setting up static files for ASGI deployment...")
    
    # Install whitenoise
    if not run_command("pip install whitenoise==6.6.0", "Installing WhiteNoise"):
        return False
    
    # Collect static files
    if not run_command("python manage.py collectstatic --noinput", "Collecting static files"):
        return False
    
    print("\n✅ Static files setup completed!")
    print("\n📝 Next steps:")
    print("1. Run: daphne -b 0.0.0.0 -p 8000 employer_project.asgi:application")
    print("2. Your static files should now be served properly")
    
    return True

if __name__ == "__main__":
    main()

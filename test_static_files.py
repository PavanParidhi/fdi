#!/usr/bin/env python
"""
Test script to verify static files are accessible
"""
import requests
import time
import sys

def test_static_files():
    """Test if static files are being served correctly"""
    base_url = "http://localhost:8000"
    
    # Wait a moment for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(3)
    
    # Test URLs
    test_urls = [
        "/static/css/Question_Style.css",
        "/static/js/Question_Script.js",
        "/static/favicon.ico"
    ]
    
    print("🧪 Testing static file serving...")
    
    for url in test_urls:
        full_url = base_url + url
        try:
            response = requests.get(full_url, timeout=5)
            if response.status_code == 200:
                print(f"✅ {url} - Status: {response.status_code}")
            else:
                print(f"❌ {url} - Status: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"❌ {url} - Error: {e}")
    
    # Test the main page
    try:
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print(f"✅ Main page - Status: {response.status_code}")
        else:
            print(f"❌ Main page - Status: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Main page - Error: {e}")

if __name__ == "__main__":
    test_static_files()

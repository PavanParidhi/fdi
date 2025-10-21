#!/usr/bin/env python3
"""
Simple URL testing script
"""
import requests

def test_urls():
    """Test various URLs"""
    print("🧪 Testing URLs")
    print("=" * 30)
    
    urls = [
        "http://localhost:8000/",
        "http://localhost:8000/admin/",
        "http://localhost:8000/ws-health/",
        "http://localhost:8000/live-interview/?token=test123",
        "http://localhost:8000/start-interview/?token=test123",
        "http://localhost:8000/candidate-interview/?token=test123"
    ]
    
    for url in urls:
        try:
            response = requests.get(url, timeout=5)
            print(f"{url.split('/')[-2] if '/' in url else 'root'}: {response.status_code}")
        except Exception as e:
            print(f"{url.split('/')[-2] if '/' in url else 'root'}: ERROR - {e}")

if __name__ == "__main__":
    test_urls()

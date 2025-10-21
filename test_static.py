#!/usr/bin/env python
import requests
import sys

def test_static_files():
    base_url = "http://localhost:8000"
    
    # Test CSS
    try:
        css_response = requests.get(f"{base_url}/static/css/Question_Style.css", timeout=5)
        print(f"CSS Status: {css_response.status_code}")
        print(f"CSS Content-Type: {css_response.headers.get('Content-Type', 'N/A')}")
        print(f"CSS Content-Length: {css_response.headers.get('Content-Length', 'N/A')}")
    except Exception as e:
        print(f"CSS Error: {e}")
    
    # Test JS
    try:
        js_response = requests.get(f"{base_url}/static/js/Question_Script.js", timeout=5)
        print(f"JS Status: {js_response.status_code}")
        print(f"JS Content-Type: {js_response.headers.get('Content-Type', 'N/A')}")
        print(f"JS Content-Length: {js_response.headers.get('Content-Length', 'N/A')}")
    except Exception as e:
        print(f"JS Error: {e}")

if __name__ == "__main__":
    test_static_files()

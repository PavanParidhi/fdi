#!/usr/bin/env python3
"""
Test URL patterns using Django's URL resolver
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employer_project.settings')
django.setup()

from django.urls import reverse
from django.test import Client

def test_url_patterns():
    """Test URL patterns using Django's URL resolver"""
    print("🧪 Testing URL Patterns with Django")
    print("=" * 50)
    
    # Test URL reversal
    try:
        live_interview_url = reverse('live_interview_page_view')
        print(f"✅ live_interview_page_view: {live_interview_url}")
    except Exception as e:
        print(f"❌ live_interview_page_view: {e}")
    
    try:
        start_interview_url = reverse('start_interview')
        print(f"✅ start_interview: {start_interview_url}")
    except Exception as e:
        print(f"❌ start_interview: {e}")
    
    try:
        candidate_interview_url = reverse('candidate_interview_page')
        print(f"✅ candidate_interview_page: {candidate_interview_url}")
    except Exception as e:
        print(f"❌ candidate_interview_page: {e}")
    
    # Test with Django test client
    print("\n🧪 Testing with Django Test Client")
    print("=" * 50)
    
    client = Client()
    
    # Test live interview with token
    try:
        response = client.get('/live-interview/?token=test123')
        print(f"live-interview: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Success")
        elif response.status_code == 400:
            print("   ⚠️ Bad Request (expected for invalid token)")
        else:
            print(f"   ❌ Unexpected status: {response.status_code}")
    except Exception as e:
        print(f"live-interview: ERROR - {e}")
    
    # Test start interview with token
    try:
        response = client.get('/start-interview/?token=test123')
        print(f"start-interview: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Success")
        elif response.status_code == 400:
            print("   ⚠️ Bad Request (expected for invalid token)")
        else:
            print(f"   ❌ Unexpected status: {response.status_code}")
    except Exception as e:
        print(f"start-interview: ERROR - {e}")
    
    # Test candidate interview with token
    try:
        response = client.get('/candidate-interview/?token=test123')
        print(f"candidate-interview: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Success")
        elif response.status_code == 400:
            print("   ⚠️ Bad Request (expected for invalid token)")
        else:
            print(f"   ❌ Unexpected status: {response.status_code}")
    except Exception as e:
        print(f"candidate-interview: ERROR - {e}")

if __name__ == "__main__":
    test_url_patterns()

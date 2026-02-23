import urllib.request
import urllib.error

try:
    response = urllib.request.urlopen('http://localhost:5000/login', timeout=3)
    print("✓ Flask app is WORKING!")
    print(f"Status: {response.status}")
    print(f"Content length: {len(response.read())} bytes")
    print("\nThe app is running successfully on http://localhost:5000")
except Exception as e:
    print(f"✗ Error: {e}")
    print("Flask app might not be responding yet. Give it a moment...")

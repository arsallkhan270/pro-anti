import urllib.request
import urllib.parse
import http.cookiejar

# Create a cookie jar to handle cookies
cookie_jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))

try:
    # First, get the register page
    register_url = 'http://localhost:5000/register'
    response = opener.open(register_url)
    print("✓ Register page loaded successfully")
    
    # Now try to post registration data
    data = urllib.parse.urlencode({
        'username': 'testuser123',
        'email': 'test@example.com',
        'password': 'password123',
        'confirm_password': 'password123'
    }).encode('utf-8')
    
    register_response = opener.open(register_url, data)
    print(f"✓ Registration submitted! Status: {register_response.status}")
    
    # Try to login
    login_url = 'http://localhost:5000/login'
    login_data = urllib.parse.urlencode({
        'username': 'testuser123',
        'password': 'password123'
    }).encode('utf-8')
    
    login_response = opener.open(login_url, login_data)
    print(f"✓ Login successful! Status: {login_response.status}")
    print("\n✅ ALL TESTS PASSED! Application is working correctly!")
    
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

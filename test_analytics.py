import urllib.request
import urllib.parse
import http.cookiejar

cookie_jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))

base = 'http://localhost:5000'

# Use a unique username to avoid duplicate registration errors
username = 'analytics_tester'
email = 'analytics@example.com'
password = 'testpass123'

# Register
try:
    opener.open(base + '/register')
    data = urllib.parse.urlencode({'username': username, 'email': email, 'password': password, 'confirm_password': password}).encode()
    resp = opener.open(base + '/register', data)
    print('Register response:', resp.status)
except Exception as e:
    print('Register error (may already exist):', e)

# Login
try:
    opener.open(base + '/login')
    data = urllib.parse.urlencode({'username': username, 'password': password}).encode()
    resp = opener.open(base + '/login', data)
    print('Login response:', resp.status)
except Exception as e:
    print('Login error:', e)

# Get analytics
try:
    resp = opener.open(base + '/analytics')
    content = resp.read().decode('utf-8')
    ok = ('id="categoryChart"' in content) and ('id="monthlyChart"' in content)
    print('Analytics page status:', resp.status, 'charts found:', ok)
    if not ok:
        # print a snippet
        print(content[:1000])
except Exception as e:
    print('Analytics request error:', e)

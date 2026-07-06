import urllib.request, urllib.parse, http.cookiejar, re

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

resp = opener.open('http://127.0.0.1:8000/employee_login/searchleave/')
html = resp.read().decode('utf-8')

m = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html)
if not m:
    print('CSRF token not found')
    raise SystemExit(1)

token = m.group(1)
print('CSRF token:', token)

data = urllib.parse.urlencode({'text1':'123','text2':'John','csrfmiddlewaretoken': token}).encode('utf-8')
req = urllib.request.Request('http://127.0.0.1:8000/searchleaveprocess/', data=data)
resp2 = opener.open(req)
print('POST response status:', resp2.getcode())
print(resp2.read().decode('utf-8')[:1000])

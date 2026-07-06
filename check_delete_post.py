import urllib.request, urllib.parse, http.cookiejar, re

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

resp = opener.open('http://127.0.0.1:8000/employee_login/deleterecords/')
html = resp.read().decode('utf-8')

match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html)
if not match:
    raise SystemExit('CSRF token not found')
token = match.group(1)
print('token', token)

post_data = urllib.parse.urlencode({'text1': 'dummy', 'csrfmiddlewaretoken': token}).encode('utf-8')
req = urllib.request.Request('http://127.0.0.1:8000/deleterecordprocess/', data=post_data)
req.add_header('Content-Type', 'application/x-www-form-urlencoded')
resp2 = opener.open(req)
print('status', resp2.getcode())
print(resp2.read().decode('utf-8')[:400])

import json
import urllib.request

payload = {
    "code": 'print("hi"',
    "error": "SyntaxError: '(' was never closed",
    "language": "Telugu",
}

req = urllib.request.Request(
    "http://127.0.0.1:5000/debug",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)

with urllib.request.urlopen(req) as resp:
    result = json.load(resp)

print(json.dumps(result, ensure_ascii=False, indent=2))
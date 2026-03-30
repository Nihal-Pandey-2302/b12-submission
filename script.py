import hashlib
import hmac
import json
from datetime import datetime, timezone

import requests

SECRET = "hello-there-from-b12"
URL = "https://b12.io/apply/submission"

data = {
    "action_run_link": "https://github.com/Nihal-Pandey-2302/b12-submission/actions/runs/23765927628",
    "email": "pandeynihal232@gmail.com",
    "name": "Nihal Pandey",
    "repository_link": "https://github.com/Nihal-Pandey-2302/b12-submission.git",
    "resume_link": "https://drive.google.com/file/d/1THIbXjYEOND1GFPe3py0SqWvg99fDXXL/view",
    "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}

# sort keys, no extra whitespace — same bytes for hashing and sending
body = json.dumps(data, separators=(",", ":"), sort_keys=True).encode("utf-8")

sig = hmac.new(SECRET.encode("utf-8"), body, hashlib.sha256).hexdigest()

headers = {
    "Content-Type": "application/json",
    "X-Signature-256": f"sha256={sig}",
}

resp = requests.post(URL, data=body, headers=headers)

print(f"Status: {resp.status_code}")
print(f"Response: {resp.text}")

try:
    result = resp.json()
    if "receipt" in result:
        print(f"\nReceipt: {result['receipt']}")
except Exception:
    pass

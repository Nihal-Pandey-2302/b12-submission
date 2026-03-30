import hashlib
import hmac
import json
from datetime import datetime, timezone

import requests

SECRET = "hello-there-from-b12"
ENDPOINT = "https://b12.io/apply/submission"

payload = {
    "action_run_link": "https://github.com/Nihal-Pandey-2302/b12-submission/actions/runs/23765927628",
    "email": "pandeynihal232@gmail.com",
    "name": "Nihal Pandey",
    "repository_link": "https://github.com/Nihal-Pandey-2302/b12-submission.git",
    "resume_link": "https://drive.google.com/file/d/1THIbXjYEOND1GFPe3py0SqWvg99fDXXL/view",
    "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}

# compact, sorted — must match what gets sent
raw_body = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")

digest = hmac.new(SECRET.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()
sig_header = f"sha256={digest}"

headers = {
    "Content-Type": "application/json",
    "X-Signature-256": sig_header,
}

resp = requests.post(ENDPOINT, data=raw_body, headers=headers)

print(f"Status: {resp.status_code}")
print(f"Response: {resp.text}")

try:
    data = resp.json()
    if "receipt" in data:
        print(f"\nReceipt: {data['receipt']}")
except Exception:
    pass

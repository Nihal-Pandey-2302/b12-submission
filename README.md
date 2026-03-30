Simple script to submit application payload via GitHub Actions.

Main focus was keeping the payload formatting and signature generation exact.

## Run locally

```bash
pip install -r requirements.txt
python script.py
```

## How it works

Sends a POST to `https://b12.io/apply/submission` with a JSON payload signed using HMAC-SHA256.

The JSON body is compact and alphabetically sorted before hashing — the exact same bytes are sent as the request body.

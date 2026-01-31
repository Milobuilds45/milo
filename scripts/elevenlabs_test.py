import requests
import json

headers = {'xi-api-key': 'sk_b78c4f2b7f1a5c5bcb169d7d5482ad6d6954c0142078c282'}

# Get default voices
response = requests.get('https://api.elevenlabs.io/v1/voices', headers=headers)
print("Status:", response.status_code)
data = response.json()
print(json.dumps(data, indent=2)[:2000])

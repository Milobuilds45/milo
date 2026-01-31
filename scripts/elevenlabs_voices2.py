import requests
import json

headers = {'xi-api-key': 'sk_602e05e95d0f7da51d5082477f5ece76187717a7174ba455'}

# Get available voices
response = requests.get('https://api.elevenlabs.io/v1/voices', headers=headers)
print("Status:", response.status_code)
data = response.json()

if response.status_code == 200:
    voices = data.get('voices', [])
    print(f"Found {len(voices)} voices:\n")
    for v in voices:
        labels = v.get('labels', {})
        print(f"- {v['name']} | ID: {v['voice_id']}")
        print(f"  Labels: {labels}")
        print()
else:
    print(data)

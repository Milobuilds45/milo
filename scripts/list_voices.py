import os
import requests
import json

api_key = "sk_602e05e95d0f7da51d5082477f5ece76187717a7174ba455"
url = "https://api.elevenlabs.io/v1/voices"
headers = {"xi-api-key": api_key}

response = requests.get(url, headers=headers)
if response.status_code == 200:
    voices = response.json().get('voices', [])
    for v in voices:
        print(f"ID: {v['voice_id']} | Name: {v['name']} | Gender: {v.get('labels', {}).get('gender')}")
else:
    print(f"Error: {response.status_code} - {response.text}")

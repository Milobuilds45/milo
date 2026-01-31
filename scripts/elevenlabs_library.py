import requests

headers = {'xi-api-key': 'sk_b78c4f2b7f1a5c5bcb169d7d5482ad6d6954c0142078c282'}

# Search shared voice library for confident male voices
response = requests.get(
    'https://api.elevenlabs.io/v1/shared-voices',
    headers=headers,
    params={
        'page_size': 20,
        'gender': 'male',
        'use_cases': 'narrative_story',
        'sort': 'trending'
    }
)

data = response.json()
print(f"Found {len(data.get('voices', []))} voices:\n")

for v in data.get('voices', []):
    print(f"- {v.get('name', 'Unknown')}")
    print(f"  ID: {v.get('voice_id', 'N/A')}")
    print(f"  Accent: {v.get('accent', 'N/A')}")
    print(f"  Age: {v.get('age', 'N/A')}")
    print(f"  Description: {v.get('description', 'N/A')[:100]}")
    print(f"  Preview: {v.get('preview_url', 'N/A')}")
    print()

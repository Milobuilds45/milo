import requests

headers = {'xi-api-key': 'sk_b78c4f2b7f1a5c5bcb169d7d5482ad6d6954c0142078c282'}

# Get voices from library
response = requests.get('https://api.elevenlabs.io/v1/voices', headers=headers)
voices = response.json()

print('Available voices:')
for v in voices.get('voices', []):
    labels = v.get('labels', {})
    gender = labels.get('gender', 'unknown')
    accent = labels.get('accent', 'unknown')
    age = labels.get('age', 'unknown')
    desc = labels.get('description', '')
    use_case = labels.get('use_case', '')
    
    # Filter for male voices that might work for Bobby
    if gender == 'male':
        print(f"- {v['name']} | ID: {v['voice_id']}")
        print(f"  Accent: {accent} | Age: {age}")
        print(f"  Use case: {use_case}")
        print(f"  Description: {desc}")
        print()

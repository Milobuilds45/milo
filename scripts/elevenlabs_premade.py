import requests

headers = {'xi-api-key': 'sk_b78c4f2b7f1a5c5bcb169d7d5482ad6d6954c0142078c282'}

# Try to list models instead
response = requests.get('https://api.elevenlabs.io/v1/models', headers=headers)
print("Models Status:", response.status_code)
print(response.json())

# Try user info
response2 = requests.get('https://api.elevenlabs.io/v1/user', headers=headers)
print("\nUser Status:", response2.status_code)
print(response2.json())

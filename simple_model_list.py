#!/usr/bin/env python3

import requests
import json

API_KEY = "AIzaSyAydhdM1XhL6IjMQcMcJujRJwqse59jIyM"

url = f"https://generativelanguage.googleapis.com/v1beta/models"
response = requests.get(url, params={"key": API_KEY})

if response.status_code == 200:
    result = response.json()
    
    print("Available Models:")
    
    if 'models' in result:
        for model in result['models']:
            name = model.get('name', '').replace('models/', '')
            methods = model.get('supportedGenerationMethods', [])
            
            # Look for image-related models
            if any(keyword in name.lower() for keyword in ['image', 'vision', 'imagen']):
                print(f"IMAGE MODEL: {name} - Methods: {methods}")
            else:
                print(f"Model: {name} - Methods: {methods}")
else:
    print(f"Error: {response.status_code}")
    print(response.text)
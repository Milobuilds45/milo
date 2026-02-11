#!/usr/bin/env python3
"""
Debug Gemini Image Response
"""

import requests
import json

API_KEY = "AIzaSyAydhdM1XhL6IjMQcMcJujRJwqse59jIyM"

def debug_gemini_response():
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent"
    
    data = {
        "contents": [{
            "parts": [{
                "text": "Create an image of a young tech professional"
            }]
        }]
    }
    
    response = requests.post(url, headers={"Content-Type": "application/json"}, json=data, params={"key": API_KEY})
    
    if response.status_code == 200:
        result = response.json()
        print("=== FULL RESPONSE ===")
        print(json.dumps(result, indent=2))
        
        if 'candidates' in result:
            content = result['candidates'][0]['content']['parts']
            print("\n=== CONTENT PARTS ===")
            for i, part in enumerate(content):
                print(f"Part {i}: {part}")
                
    else:
        print(f"Error: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    debug_gemini_response()
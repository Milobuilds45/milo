#!/usr/bin/env python3

import requests
import json
import re

API_KEY = "AIzaSyAydhdM1XhL6IjMQcMcJujRJwqse59jIyM"

def try_nano_banana():
    url = f"https://generativelanguage.googleapis.com/v1beta/models/nano-banana-pro-preview:generateContent"
    
    headers = {"Content-Type": "application/json"}
    
    data = {
        "contents": [{
            "parts": [{
                "text": "Create an image of Milo, a young AI assistant with fresh-out-of-college energy and startup COO vibes. He should look enthusiastic and tech-savvy, maybe mid-20s with an approachable but driven expression. Modern tech workspace background."
            }]
        }]
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, params={"key": API_KEY})
        
        if response.status_code == 200:
            result = response.json()
            print("SUCCESS with nano-banana-pro-preview!")
            print(json.dumps(result, indent=2))
            
            # Look for image URLs
            if 'candidates' in result:
                content = result['candidates'][0]['content']['parts']
                for part in content:
                    if 'text' in part:
                        text = part['text']
                        # Look for any image URLs
                        urls = re.findall(r'https://[^\s\)]+\.(png|jpg|jpeg|webp)', text)
                        if urls:
                            print(f"Found image URLs: {urls}")
                            
                            # Try to download the first one quickly
                            try:
                                img_response = requests.get(urls[0], timeout=5)
                                if img_response.status_code == 200:
                                    with open('milo_nano_banana.png', 'wb') as f:
                                        f.write(img_response.content)
                                    print("Successfully downloaded milo_nano_banana.png!")
                                    return True
                            except Exception as e:
                                print(f"Download failed: {e}")
            
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"Exception: {e}")
    
    return False

if __name__ == "__main__":
    try_nano_banana()
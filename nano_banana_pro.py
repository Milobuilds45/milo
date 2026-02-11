#!/usr/bin/env python3
"""
Nano Banana Pro - Proper Gemini Image Generation
"""

import requests
import re
import sys

API_KEY = "AIzaSyAydhdM1XhL6IjMQcMcJujRJwqse59jIyM"

def generate_milo_image():
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent"
    
    headers = {"Content-Type": "application/json"}
    
    data = {
        "contents": [{
            "parts": [{
                "text": "Generate an image of Milo, a young AI assistant with fresh-out-of-college energy and startup COO vibes. He should look enthusiastic and tech-savvy, maybe mid-20s with an approachable but driven expression. Think eager intern energy but with the confidence of someone who builds things fast. Maybe holding a laptop or tools, with a modern tech workspace background. Clean, professional but energetic aesthetic."
            }]
        }]
    }
    
    response = requests.post(url, headers=headers, json=data, params={"key": API_KEY})
    
    if response.status_code == 200:
        result = response.json()
        
        if 'candidates' in result:
            content = result['candidates'][0]['content']['parts']
            
            # Look for image URL in the response
            for part in content:
                if 'text' in part:
                    text = part['text']
                    # Extract image URL from markdown format
                    url_match = re.search(r'https://[^\)]+\.png', text)
                    if url_match:
                        image_url = url_match.group()
                        print(f"Image URL: {image_url}")
                        
                        # Download immediately
                        try:
                            img_response = requests.get(image_url, timeout=10)
                            if img_response.status_code == 200:
                                with open('milo_avatar.png', 'wb') as f:
                                    f.write(img_response.content)
                                print("Successfully saved milo_avatar.png")
                                return True
                            else:
                                print(f"Failed to download: {img_response.status_code}")
                        except Exception as e:
                            print(f"Download error: {e}")
                            
        print("No image URL found in response")
        return False
    else:
        print(f"API Error: {response.status_code} - {response.text}")
        return False

if __name__ == "__main__":
    generate_milo_image()
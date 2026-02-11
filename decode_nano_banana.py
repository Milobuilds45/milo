#!/usr/bin/env python3

import requests
import json
import base64

API_KEY = "AIzaSyAydhdM1XhL6IjMQcMcJujRJwqse59jIyM"

def decode_nano_banana_image():
    url = f"https://generativelanguage.googleapis.com/v1beta/models/nano-banana-pro-preview:generateContent"
    
    headers = {"Content-Type": "application/json"}
    
    data = {
        "contents": [{
            "parts": [{
                "text": "Create an image of Milo, a young AI assistant with startup energy"
            }]
        }]
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, params={"key": API_KEY})
        
        if response.status_code == 200:
            result = response.json()
            
            # Look for image data in the response
            if 'candidates' in result:
                candidate = result['candidates'][0]
                if 'content' in candidate and 'parts' in candidate['content']:
                    for part in candidate['content']['parts']:
                        if 'inlineData' in part:
                            # Handle inline image data
                            image_data = part['inlineData']['data']
                            mime_type = part['inlineData']['mimeType']
                            
                            print(f"Found inline image data: {mime_type}")
                            
                            # Decode base64 image
                            image_bytes = base64.b64decode(image_data)
                            
                            # Save the image
                            filename = 'milo_avatar.png'
                            with open(filename, 'wb') as f:
                                f.write(image_bytes)
                            
                            print(f"Successfully saved {filename}!")
                            return True
                            
                        elif 'text' in part:
                            # Check if the text contains base64 image data
                            text = part['text']
                            if len(text) > 1000 and not any(char in text for char in [' ', '\n', 'http']):
                                # Looks like base64 data
                                try:
                                    print("Attempting to decode text as base64 image...")
                                    image_bytes = base64.b64decode(text)
                                    
                                    # Save as PNG
                                    filename = 'milo_avatar.png'
                                    with open(filename, 'wb') as f:
                                        f.write(image_bytes)
                                    
                                    print(f"Successfully decoded and saved {filename}!")
                                    return True
                                    
                                except Exception as e:
                                    print(f"Base64 decode failed: {e}")
            
            print("No image data found in expected format")
            print(f"Full response: {json.dumps(result, indent=2)}")
            
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"Exception: {e}")
    
    return False

if __name__ == "__main__":
    decode_nano_banana_image()
#!/usr/bin/env python3
"""
Try different image generation endpoints
"""

import requests
import json

API_KEY = "AIzaSyAydhdM1XhL6IjMQcMcJujRJwqse59jIyM"

def try_imagen_models():
    """
    Try different image generation model endpoints
    """
    
    # Different possible endpoints and models
    endpoints_to_try = [
        # Vertex AI endpoints
        "https://us-central1-aiplatform.googleapis.com/v1/projects/your-project/locations/us-central1/publishers/google/models/imagen-3.0-generate-001:predict",
        
        # Generative AI endpoints
        "https://generativelanguage.googleapis.com/v1beta/models/imagen-3-pro:generateImage", 
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-vision:generateImage",
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro-vision:generateImage",
        
        # Try generateContent with different models
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro-vision:generateContent",
    ]
    
    prompt = "Create an image of Milo, a young AI assistant with startup energy"
    
    for endpoint in endpoints_to_try:
        try:
            print(f"\nTrying: {endpoint}")
            
            headers = {"Content-Type": "application/json"}
            
            # Try different payload formats
            payloads_to_try = [
                # Standard generateContent format
                {
                    "contents": [{
                        "parts": [{
                            "text": f"Generate an image: {prompt}"
                        }]
                    }]
                },
                
                # Image-specific format
                {
                    "prompt": prompt,
                    "number_of_images": 1
                },
                
                # Another format
                {
                    "instances": [{
                        "prompt": prompt
                    }]
                }
            ]
            
            for payload in payloads_to_try:
                response = requests.post(
                    endpoint,
                    headers=headers,
                    json=payload,
                    params={"key": API_KEY},
                    timeout=10
                )
                
                print(f"Status: {response.status_code}")
                if response.status_code == 200:
                    result = response.json()
                    print(f"SUCCESS! Response: {json.dumps(result, indent=2)}")
                    return True
                else:
                    print(f"Error: {response.text}")
                    
        except Exception as e:
            print(f"Exception: {e}")
    
    return False

if __name__ == "__main__":
    try_imagen_models()
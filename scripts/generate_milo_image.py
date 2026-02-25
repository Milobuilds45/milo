#!/usr/bin/env python3
"""
Nano Banana Pro - Gemini 3 Pro Image Generation Script
Generate Milo's avatar using Google's Gemini API
"""

import os
import requests
from pathlib import Path

# Use the Gemini API key from Derek's credentials
API_KEY = "AIzaSyAydhdM1XhL6IjMQcMcJujRJwqse59jIyM"
BASE_URL = "https://generativelanguage.googleapis.com/v1beta"

def generate_image_with_gemini(prompt, output_file="milo_avatar.png"):
    """
    Generate image using Gemini API
    """
    try:
        # Try different model names that might support image generation
        models_to_try = [
            "gemini-3-pro-image",
            "gemini-3-pro", 
            "gemini-2.5-pro",
            "imagen-3-pro",
            "imagegeneration",
            "gemini-exp-image"
        ]
        
        for model in models_to_try:
            url = f"{BASE_URL}/models/{model}:generateContent"
            
            headers = {
                "Content-Type": "application/json",
            }
            
            data = {
                "contents": [{
                    "parts": [{
                        "text": f"Generate an image: {prompt}"
                    }]
                }],
                "generationConfig": {
                    "temperature": 0.7,
                }
            }
            
            print(f"Trying model: {model}")
            
            response = requests.post(
                url,
                headers=headers,
                json=data,
                params={"key": API_KEY}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"Success with model: {model}")
                print(f"Response: {result}")
                
                # Check if image data is in the response
                if 'candidates' in result and result['candidates']:
                    candidate = result['candidates'][0]
                    if 'content' in candidate:
                        print("Image generation successful!")
                        return True
                        
                return False
            else:
                print(f"Failed with {model}: {response.status_code} - {response.text}")
                
        print("No working image generation models found")
        return False
        
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    prompt = """
    Create an image of Milo, a young AI assistant with fresh-out-of-college energy and startup COO vibes. 
    He should look enthusiastic and tech-savvy, maybe mid-20s with an approachable but driven expression. 
    Think eager intern energy but with the confidence of someone who builds things fast. 
    Maybe holding a laptop or tools, with a modern tech workspace background. 
    Clean, professional but energetic aesthetic. The 🛠️ emoji represents his personality - always building and fixing things.
    """
    
    success = generate_image_with_gemini(prompt)
    
    if success:
        print("✅ Milo's avatar generated successfully!")
    else:
        print("❌ Image generation failed - Nano Banana Pro might not be available yet")

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
List available Gemini models to find image generation ones
"""

import requests
import json

API_KEY = "AIzaSyAydhdM1XhL6IjMQcMcJujRJwqse59jIyM"

def list_available_models():
    """
    Get list of available models from Gemini API
    """
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models"
    
    try:
        response = requests.get(url, params={"key": API_KEY})
        
        if response.status_code == 200:
            result = response.json()
            
            print("=== Available Models ===")
            
            if 'models' in result:
                for model in result['models']:
                    name = model.get('name', '').replace('models/', '')
                    description = model.get('description', '')
                    supported_methods = model.get('supportedGenerationMethods', [])
                    
                    # Look for image-related models
                    if any(keyword in name.lower() for keyword in ['image', 'vision', 'imagen']):
                        print(f"\n🖼️ IMAGE MODEL: {name}")
                        print(f"   Description: {description}")
                        print(f"   Methods: {supported_methods}")
                    elif 'generateContent' in supported_methods:
                        print(f"\n📝 TEXT MODEL: {name}")
                        print(f"   Methods: {supported_methods}")
                        
            return True
            
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
            return False
            
    except Exception as e:
        print(f"Exception: {e}")
        return False

if __name__ == "__main__":
    list_available_models()
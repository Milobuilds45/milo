#!/usr/bin/env python3
"""
Generate images using Gemini 3 Pro Image (Nano Banana Pro).
Usage:
  python generate_image.py "a golden retriever wearing a top hat"
  python generate_image.py "a golden retriever" --output dog.png
  python generate_image.py "make this image look like a watercolor" --input photo.jpg
"""

import argparse
import base64
import os
import sys
import time

try:
    import google.generativeai as genai
    from google.generativeai import types
except ImportError:
    print("ERROR: google-generativeai not installed. Run: pip install google-generativeai")
    sys.exit(1)

# API Key - check env vars (GEMINI_API_KEY or GOOGLE_API_KEY)
API_KEY = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
if not API_KEY:
    print("ERROR: Set GEMINI_API_KEY or GOOGLE_API_KEY environment variable")
    sys.exit(1)

# Model - Nano Banana Pro (Gemini 3 Pro Image)
MODEL = "gemini-3-pro-image-preview"

def generate_image(prompt, output_path=None, input_image=None):
    """Generate an image from a text prompt, optionally with an input image for editing."""
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel(MODEL)
    
    # Build content parts
    contents = []
    
    # If input image provided (for editing), include it
    if input_image:
        if not os.path.exists(input_image):
            print(f"ERROR: Input image not found: {input_image}")
            sys.exit(1)
        
        # Detect mime type
        ext = os.path.splitext(input_image)[1].lower()
        mime_map = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.gif': 'image/gif'}
        mime_type = mime_map.get(ext, 'image/jpeg')
        
        with open(input_image, 'rb') as f:
            image_data = f.read()
        
        contents.append({
            "inline_data": {
                "mime_type": mime_type,
                "data": base64.b64encode(image_data).decode('utf-8')
            }
        })
    
    contents.append(prompt)
    
    # Set default output path
    if not output_path:
        timestamp = int(time.time())
        output_path = f"generated_{timestamp}.png"
    
    print(f"Generating image with Nano Banana Pro...")
    print(f"Prompt: {prompt}")
    if input_image:
        print(f"Input image: {input_image}")
    
    try:
        response = model.generate_content(
            contents,
            generation_config=types.GenerationConfig(
                response_mime_type="image/png",
                max_output_tokens=8192
            )
        )
        
        # Extract and save image(s)
        saved = []
        if response.parts:
            for i, part in enumerate(response.parts):
                if hasattr(part, 'inline_data') and part.inline_data:
                    image_data = base64.b64decode(part.inline_data.data)
                    if i == 0:
                        save_path = output_path
                    else:
                        base, ext = os.path.splitext(output_path)
                        save_path = f"{base}_{i}{ext}"
                    
                    with open(save_path, 'wb') as f:
                        f.write(image_data)
                    saved.append(save_path)
                    print(f"Saved: {save_path} ({len(image_data):,} bytes)")
                elif hasattr(part, 'text') and part.text:
                    print(f"Model response: {part.text}")
        
        if not saved:
            print("WARNING: No image was generated. The model may have returned text only.")
            if hasattr(response, 'text'):
                print(f"Response: {response.text}")
            return None
        
        return saved[0] if len(saved) == 1 else saved
        
    except Exception as e:
        print(f"ERROR: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Generate images with Gemini 3 Pro Image (Nano Banana Pro)")
    parser.add_argument("prompt", help="Text prompt for image generation")
    parser.add_argument("--output", "-o", help="Output file path (default: generated_<timestamp>.png)")
    parser.add_argument("--input", "-i", dest="input_image", help="Input image for editing/transformation")
    
    args = parser.parse_args()
    result = generate_image(args.prompt, args.output, args.input_image)
    
    if result:
        if isinstance(result, list):
            print(f"\nGenerated {len(result)} images:")
            for r in result:
                print(f"  {os.path.abspath(r)}")
        else:
            print(f"\nImage ready: {os.path.abspath(result)}")

if __name__ == "__main__":
    main()

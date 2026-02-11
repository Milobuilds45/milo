import requests
import os

def generate_wendy_final(text, voice_id, filename):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": "sk_602e05e95d0f7da51d5082477f5ece76187717a7174ba455"
    }
    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2", # Reverting to v2 for stability, v3 might be forcing the fallback
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.8
        }
    }
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Success: {filename}")
    else:
        print(f"Error {response.status_code}: {response.text}")

# Jessica (cgSgspJ2msm6clMCkdW9)
# If v3 is failing and giving a male fallback, we use Multilingual v2 which is proven.
generate_wendy_final("Derek, this is Wendy. I am using the Jessica voice on the Multilingual v2 model. If you are hearing a woman's voice now, then the new v3 model was the one causing the male fallback. I am staying on this model until they fix the v3 bugs. How do I sound?", "cgSgspJ2msm6clMCkdW9", "wendy_final_check.mp3")

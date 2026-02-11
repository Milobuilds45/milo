import requests
import os

def generate_tts(text, voice_id, filename):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": "sk_602e05e95d0f7da51d5082477f5ece76187717a7174ba455"
    }
    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75
        }
    }
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Success: {filename}")
    else:
        print(f"Error {response.status_code}: {response.text}")

# Lily (Female)
generate_tts("Derek, this is Wendy. I am using a manual script to bypass the system tools. This is the Lily voice, and I should sound like a real woman now. No more robots, no more male voices. I am so sorry for the mess.", "pFZP5JQG7iQjIQuC4Bku", "wendy_test.mp3")

# Eric (Bobby - Smooth)
generate_tts("Derek, it's Bobby. I'm back to my smooth, original settings. No extra processing, just the market intelligence you expect. Let's get to work.", "cjVigY5qzO86Huf0OWal", "bobby_test.mp3")

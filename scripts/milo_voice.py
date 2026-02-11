import requests
import os

def generate_milo_v3(text, voice_id, filename):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": "sk_602e05e95d0f7da51d5082477f5ece76187717a7174ba455"
    }
    data = {
        "text": text,
        "model_id": "eleven_v3",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75,
            "style": 0.5,
            "use_speaker_boost": True
        }
    }
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Success: {filename}")
    else:
        print(f"Error {response.status_code}: {response.text}")

# Chris (iP95p4xoKVk53GoZ742B) - Milo's high-energy choice
milo_text = "Derek, this is the new Milo. I've upgraded my own pipes to the ElevenLabs v3 Expressive model. I'm using the Chris voice because it's got that high-energy, startup COO vibe we're building with. I'm ready to keep this momentum going. How do I sound?"

generate_milo_v3(milo_text, "iP95p4xoKVk53GoZ742B", "milo_v3_expressive.mp3")

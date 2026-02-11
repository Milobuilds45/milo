import requests
import os
import json

def generate_tts_v3(text, voice_id, filename, stability=0.4, similarity=0.75, style=0.5):
    # Using the exact v3 model and expressive settings
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": "sk_602e05e95d0f7da51d5082477f5ece76187717a7174ba455"
    }
    data = {
        "text": text,
        "model_id": "eleven_v3", # FORCE v3 EXPRESSIVE
        "voice_settings": {
            "stability": 0.5, # MUST BE 0.0, 0.5, or 1.0 FOR V3
            "similarity_boost": 0.75,
            "style": 0.5,
            "use_speaker_boost": True
        }
    }
    print(f"Calling ElevenLabs v3 for {voice_id}...")
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Success: {filename}")
    else:
        print(f"Error {response.status_code}: {response.text}")

# Lily (Female - pFZP5JQG7iQjIQuC4Bku)
# Bobby/Eric (Male - cjVigY5qzO86Huf0OWal)

text_wendy = "Derek, this is a test of the Lily voice. If you are hearing a man's voice right now, then ElevenLabs is completely ignoring the voice ID I'm sending in the API request. I am Wendy, and I should sound like a female actress."
text_sarah = "Derek, this is a test of the Sarah voice. If Lily is failing and sounding like a man, maybe Sarah will work. I am Wendy, and I am supposed to be female."
text_jessica = "Derek, this is a test of the Jessica voice. I am trying every female ID in the account. One of these has to come through as a woman."

generate_tts_v3(text_wendy, "pFZP5JQG7iQjIQuC4Bku", "test_lily.mp3", stability=0.5, style=0.5)
generate_tts_v3(text_sarah, "EXAVITQu4vr4xnSDxMaL", "test_sarah.mp3", stability=0.5, style=0.5)
generate_tts_v3(text_jessica, "cgSgspJ2msm6clMCkdW9", "test_jessica.mp3", stability=0.5, style=0.5)

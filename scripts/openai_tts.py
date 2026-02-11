import os
import requests

def generate_openai_tts(text, voice, filename):
    api_key = os.environ.get("OPENAI_API_KEY", "")
    url = "https://api.openai.com/v1/audio/speech"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "tts-1-hd",
        "input": text,
        "voice": voice
    }
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Success: {filename}")
    else:
        print(f"Error {response.status_code}: {response.text}")

generate_openai_tts("Derek, this is Wendy using the OpenAI Sage voice. I'm bypassing ElevenLabs entirely to make sure you hear a clear, female voice that isn't robotic. Is this better?", "sage", "wendy_openai.mp3")
generate_openai_tts("Derek, it's Bobby. This is the OpenAI Onyx voice. It should be smooth, natural, and free of any robotic artifacts. Let me know if this hits the mark.", "onyx", "bobby_openai.mp3")

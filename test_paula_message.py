#!/usr/bin/env python3

import requests
import json

# Gateway API details from config
url = "http://localhost:18789/api/message"
headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer d99386fc7415bcfb9020de68e8d9c09b81c531a3b1deda9e"
}

# Try to send message AS Paula
data = {
    "action": "send",
    "channel": "telegram", 
    "accountId": "paula",
    "target": "8276970791",
    "message": "Got a ping from Milo about dbtech45 brand spec sheet. Working on comprehensive color palette and design system now. Derek emphasized 'Color is everything' - focusing on that."
}

try:
    response = requests.post(url, headers=headers, json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        print("SUCCESS - Paula message sent!")
    else:
        print("FAILED - Paula message not sent")
        
except Exception as e:
    print(f"Error: {e}")
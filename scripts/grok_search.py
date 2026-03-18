#!/usr/bin/env python3
"""
Grok X/Social Search - Uses xAI SDK with X Search tool
For searching X/Twitter posts, users, threads in real-time
"""
import sys
import os
import io

# Force UTF-8 output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

if not os.environ.get("XAI_API_KEY"):
    raise RuntimeError("XAI_API_KEY not set — add it to environment variables")

from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import web_search, x_search

def search_x(query: str):
    """Search X/Twitter using Grok's X Search tool"""
    client = Client()
    
    chat = client.chat.create(
        model="grok-4-fast",
        tools=[x_search()],
    )
    
    chat.append(user(f"Search X/Twitter for: {query}. Report what people are saying, notable accounts, and overall sentiment."))
    response = chat.sample()
    
    output = response.content
    
    # Add citations if present
    if response.citations:
        output += "\n\n**Sources:**\n" + "\n".join(f"- {c}" for c in response.citations[:10])
    
    print(output)
    return output

def search_web_grok(query: str):
    """Search the web using Grok's Web Search tool"""
    client = Client()
    
    chat = client.chat.create(
        model="grok-4-fast",
        tools=[web_search()],
    )
    
    chat.append(user(query))
    response = chat.sample()
    
    output = response.content
    if response.citations:
        output += "\n\n**Sources:**\n" + "\n".join(f"- {c}" for c in response.citations[:10])
    
    print(output)
    return output

def chat_grok(prompt: str):
    """Plain Grok chat without tools"""
    client = Client()
    
    chat = client.chat.create(
        model="grok-4-fast",
    )
    
    chat.append(user(prompt))
    response = chat.sample()
    
    print(response.content)
    return response.content

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:", file=sys.stderr)
        print("  python grok_search.py 'search query'           # X/Twitter Search", file=sys.stderr)
        print("  python grok_search.py --web 'query'            # Web Search", file=sys.stderr)
        print("  python grok_search.py --chat 'prompt'          # Plain chat", file=sys.stderr)
        sys.exit(1)
    
    if sys.argv[1] == "--web":
        search_web_grok(" ".join(sys.argv[2:]))
    elif sys.argv[1] == "--chat":
        chat_grok(" ".join(sys.argv[2:]))
    else:
        # Default: X Search
        search_x(" ".join(sys.argv[1:]))

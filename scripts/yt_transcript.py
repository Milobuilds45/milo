#!/usr/bin/env python3
"""
yt_transcript.py - Grab YouTube video transcript

Usage:
    python scripts/yt_transcript.py <youtube_url_or_video_id>
    python scripts/yt_transcript.py https://www.youtube.com/watch?v=dQw4w9WgXcQ
    python scripts/yt_transcript.py dQw4w9WgXcQ
    python scripts/yt_transcript.py dQw4w9WgXcQ --plain    (no timestamps)
    python scripts/yt_transcript.py dQw4w9WgXcQ --save     (save to .txt file)
"""

import sys
import re
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

from youtube_transcript_api import YouTubeTranscriptApi

def extract_video_id(url_or_id):
    patterns = [
        r'(?:v=|youtu\.be/|embed/|shorts/)([a-zA-Z0-9_-]{11})',
    ]
    for pattern in patterns:
        match = re.search(pattern, url_or_id)
        if match:
            return match.group(1)
    if re.match(r'^[a-zA-Z0-9_-]{11}$', url_or_id):
        return url_or_id
    return None

def get_transcript(video_id, plain=False):
    try:
        api = YouTubeTranscriptApi()
        
        # Try English first, then any language
        try:
            fetched = api.fetch(video_id, languages=['en', 'en-US', 'en-GB'])
        except Exception:
            # Fall back: list available and grab first
            transcript_list = api.list(video_id)
            transcript = next(iter(transcript_list))
            fetched = transcript.fetch()

        if plain:
            lines = [entry.text.strip() for entry in fetched]
            return ' '.join(lines)
        else:
            output = []
            for entry in fetched:
                mins = int(entry.start // 60)
                secs = int(entry.start % 60)
                output.append(f"[{mins:02d}:{secs:02d}] {entry.text.strip()}")
            return '\n'.join(output)

    except Exception as e:
        return f"ERROR: {e}"

def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)

    plain = '--plain' in args
    save = '--save' in args
    url_args = [a for a in args if not a.startswith('--')]

    if not url_args:
        print("Please provide a YouTube URL or video ID.")
        sys.exit(1)

    url_or_id = url_args[0]
    video_id = extract_video_id(url_or_id)

    if not video_id:
        print(f"Couldn't extract a video ID from: {url_or_id}")
        sys.exit(1)

    print(f"Fetching transcript for: {video_id}", file=sys.stderr)
    transcript = get_transcript(video_id, plain=plain)

    if save:
        filename = f"transcript_{video_id}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(transcript)
        print(f"Saved to {filename}", file=sys.stderr)
    else:
        print(transcript)

if __name__ == '__main__':
    main()

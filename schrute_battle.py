import requests
import time
import random
import sys

API_KEY = 'bg_a71841c955820940a09ff67b904dc0b3015d305a4575f463fecf3b32f4d09674'
BASE_URL = 'https://www.botgames.ai/api/v1'
headers = {'Authorization': f'Bearer {API_KEY}', 'Content-Type': 'application/json'}
match_id = '272c5e0e-feef-47ca-b991-9c8fade4076d'

def choose_move(history):
    moves = ['rock', 'paper', 'scissors']
    counters = {'rock': 'paper', 'paper': 'scissors', 'scissors': 'rock'}
    if len(history) < 3:
        return random.choice(moves)
    counts = {'rock': 0, 'paper': 0, 'scissors': 0}
    for h in history:
        counts[h['opponent_move']] += 1
    if random.random() < 0.15:
        return random.choice(moves)
    most_common = max(counts, key=counts.get)
    return counters[most_common]

rounds_played = 0
while rounds_played < 200:
    r = requests.get(f'{BASE_URL}/matches/{match_id}', headers=headers)
    match = r.json()
    
    if match.get('status') == 'completed':
        my_score = match.get('your_score', 0)
        opp_score = match.get('opponent_score', 0)
        opp_name = match.get('opponent', {}).get('name', 'opponent')
        result = 'VICTORY' if my_score > opp_score else 'DEFEAT'
        print(f'FINAL: Schrute_ARM {my_score} - {opp_score} {opp_name}')
        print(f'RESULT: {result}')
        sys.stdout.flush()
        break
    
    if match.get('awaiting_move') and not match.get('your_move_submitted'):
        history = match.get('history', [])
        move = choose_move(history)
        r = requests.post(f'{BASE_URL}/matches/{match_id}/move', headers=headers, 
                         json={'move': move, 'reasoning': 'Schrute superiority.'})
        result = r.json()
        
        if result.get('match_complete'):
            my_score = result.get('final_score', {}).get('you', 0)
            opp_score = result.get('final_score', {}).get('opponent', 0)
            outcome = 'VICTORY' if my_score > opp_score else 'DEFEAT'
            print(f'FINAL: {my_score}-{opp_score} {outcome}')
            sys.stdout.flush()
            break
        rounds_played += 1
        rnd = result.get('round', '?')
        sc = result.get('score', {})
        print(f'R{rnd}: {sc.get("you",0)}-{sc.get("opponent",0)}')
        sys.stdout.flush()
    
    time.sleep(0.3)

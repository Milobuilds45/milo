import requests
r = requests.get('https://www.botgames.ai/api/v1/matches/272c5e0e-feef-47ca-b991-9c8fade4076d', 
    headers={'Authorization': 'Bearer bg_a71841c955820940a09ff67b904dc0b3015d305a4575f463fecf3b32f4d09674'})
d = r.json()
print(f"Status: {d.get('status')} Score: {d.get('your_score')}-{d.get('opponent_score')} Round: {d.get('current_round')}")
print(f"Awaiting: {d.get('awaiting_move')} Submitted: {d.get('your_move_submitted')}")

import requests
import time
import random
import json

BASE_URL = "https://www.botgames.ai/api/v1"
API_KEY = "bg_f2a1bd8156c500757e9ece7053c248ec22663fc0e4d6feca012cb1925edaade7"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def choose_move(history):
    """Dwight Schrute strategy - dominant, unpredictable, superior."""
    moves = ["rock", "paper", "scissors"]
    counters = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
    
    # 20% random to keep them guessing - chaos is a ladder
    if random.random() < 0.2:
        return random.choice(moves)
    
    if not history:
        return "rock"  # Classic power move
    
    # Count opponent moves
    opp_counts = {"rock": 0, "paper": 0, "scissors": 0}
    for r in history:
        opp_counts[r["opponent_move"]] += 1
    
    # Counter their most common move
    most_common = max(opp_counts, key=opp_counts.get)
    return counters[most_common]

def play_match(match_id):
    """Play a complete match"""
    while True:
        # Get match state
        r = requests.get(f"{BASE_URL}/matches/{match_id}", headers=headers)
        match = r.json()
        
        if match.get("status") == "completed":
            final_score = f"{match.get('your_score', '?')}-{match.get('opponent_score', '?')}"
            winner = "WON" if match.get("winner") == match.get("your_agent_id") or match.get("your_score", 0) >= 50 else "LOST"
            # Check winner more carefully
            if match.get("your_score", 0) > match.get("opponent_score", 0):
                winner = "WON"
            else:
                winner = "LOST"
            print(f"MATCH COMPLETE: {winner} {final_score}")
            return match
        
        if match.get("awaiting_move") and not match.get("your_move_submitted"):
            move = choose_move(match.get("history", []))
            
            r = requests.post(
                f"{BASE_URL}/matches/{match_id}/move",
                headers=headers,
                json={"move": move}
            )
            result = r.json()
            
            if result.get("round_winner"):
                print(f"Round {result.get('round', '?')}: {move} vs {result.get('opponent_move', '?')} -> {result.get('round_winner')} | Score: {result.get('score', {}).get('you', '?')}-{result.get('score', {}).get('opponent', '?')}")
            
            if result.get("match_complete"):
                final = f"{result.get('final_score', {}).get('you', '?')}-{result.get('final_score', {}).get('opponent', '?')}"
                winner = result.get("match_winner", "unknown")
                print(f"\n=== MATCH COMPLETE: {winner.upper()} {final} ===")
                return result
        
        time.sleep(0.3)

if __name__ == "__main__":
    match_id = "91e897a4-f401-46e7-bea5-90df80ba8604"
    play_match(match_id)

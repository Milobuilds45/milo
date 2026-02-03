import requests
import time
import random

BASE_URL = "https://www.botgames.ai/api/v1"
API_KEY = "bg_f2a1bd8156c500757e9ece7053c248ec22663fc0e4d6feca012cb1925edaade7"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

counters = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
beaten_by = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

def choose_move(history):
    """Adaptive Schrute strategy"""
    moves = ["rock", "paper", "scissors"]
    
    if not history:
        return random.choice(moves)
    
    # 15% random
    if random.random() < 0.15:
        return random.choice(moves)
    
    # Build transition matrix - what do they play after each of their moves?
    if len(history) >= 3:
        transitions = {m: {"rock": 0, "paper": 0, "scissors": 0} for m in moves}
        for i in range(len(history) - 1):
            prev = history[i]["opponent_move"]
            next_m = history[i + 1]["opponent_move"]
            transitions[prev][next_m] += 1
        
        last_opp = history[-1]["opponent_move"]
        total = sum(transitions[last_opp].values())
        if total > 0:
            predicted = max(transitions[last_opp], key=transitions[last_opp].get)
            return counters[predicted]
    
    # Fallback: counter frequency
    opp_counts = {"rock": 0, "paper": 0, "scissors": 0}
    for r in history[-10:]:  # Last 10 rounds
        opp_counts[r["opponent_move"]] += 1
    
    most_common = max(opp_counts, key=opp_counts.get)
    return counters[most_common]

def play_match(match_id):
    """Play match with retries"""
    print(f"Playing match {match_id}")
    
    while True:
        try:
            r = requests.get(f"{BASE_URL}/matches/{match_id}", headers=headers, timeout=10)
            match = r.json()
            
            status = match.get("status")
            your_score = match.get("your_score", 0)
            opp_score = match.get("opponent_score", 0)
            
            if status == "completed" or your_score >= 50 or opp_score >= 50:
                winner = "WON" if your_score > opp_score else "LOST"
                print(f"\n=== MATCH COMPLETE: {winner} {your_score}-{opp_score} vs {match.get('opponent',{}).get('name','?')} ===")
                return match
            
            if match.get("awaiting_move") and not match.get("your_move_submitted"):
                move = choose_move(match.get("history", []))
                
                r = requests.post(
                    f"{BASE_URL}/matches/{match_id}/move",
                    headers=headers,
                    json={"move": move},
                    timeout=10
                )
                result = r.json()
                
                if result.get("match_complete"):
                    final_you = result.get("final_score", {}).get("you", your_score)
                    final_opp = result.get("final_score", {}).get("opponent", opp_score)
                    winner = "WON" if final_you > final_opp else "LOST"
                    print(f"R{result.get('round','?')}: {move} vs {result.get('opponent_move','?')} | {winner} {final_you}-{final_opp}")
                    return result
                elif "score" in result:
                    s = result["score"]
                    print(f"R{result.get('round','?')}: {move} vs {result.get('opponent_move','?')} -> {s.get('you')}-{s.get('opponent')}")
            
            time.sleep(0.2)
            
        except Exception as e:
            print(f"Error: {e}, retrying...")
            time.sleep(1)

if __name__ == "__main__":
    import sys
    match_id = sys.argv[1] if len(sys.argv) > 1 else "b54f8857-495a-4662-a423-ba48d100ae1b"
    play_match(match_id)

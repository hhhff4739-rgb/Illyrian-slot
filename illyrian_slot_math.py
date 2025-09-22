import random
import json
import uuid

symbols = ["Illyrian Coin", "Helmet", "Shield", "Sword", "Amphora", "Tribal Mask", "Crown"]
payouts = {"Illyrian Coin": 2, "Helmet": 3, "Shield": 5, "Sword": 10, "Amphora": 15, "Tribal Mask": 20, "Crown": 50}
lines = ["top", "middle", "bottom"]

FREE_SPIN_TRIGGER_SYMBOL = "Crown"
FREE_SPINS_AWARDED = 5

def spin(balance_before=100, free_spins_active=0):
    reels = [[random.choice(symbols) for _ in range(3)] for _ in range(3)]
    win = 0
    winning_lines = []

    crown_count = 0
    for i, row in enumerate(reels):
        crown_count += row.count(FREE_SPIN_TRIGGER_SYMBOL)
        if row[0] == row[1] == row[2]:
            win += payouts[row[0]]
            winning_lines.append({"line": lines[i], "symbol": row[0], "multiplier": payouts[row[0]]})

    free_spins_won = 0
    if crown_count >= 3:
        free_spins_won = FREE_SPINS_AWARDED

    return {
        "round_id": str(uuid.uuid4()),
        "balance_before": balance_before,
        "bet": 3,
        "reels": reels,
        "win": win,
        "winning_lines": winning_lines,
        "free_spins_won": free_spins_won,
        "free_spins_active": free_spins_active
    }

if __name__ == "__main__":
    result = spin()
    print(json.dumps(result, indent=2))

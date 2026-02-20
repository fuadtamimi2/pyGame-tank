import json, os

PATH = os.path.join("data", "highscores.json")

def load_highscores():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(PATH):
        save_highscores({"best_score": 0})
    with open(PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_highscores(data):
    os.makedirs("data", exist_ok=True)
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

import json, os

PATH = os.path.join("data", "settings.json")

DEFAULTS = {
    "player_speed": 320.0,
    "enemy_speed": 185.0,
    "spawn_start": 1.2,
    "spawn_min": 0.45
}

def load_settings():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(PATH):
        save_settings(DEFAULTS)
    with open(PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    # ensure keys exist
    for k, v in DEFAULTS.items():
        data.setdefault(k, v)
    return data

def save_settings(data):
    os.makedirs("data", exist_ok=True)
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

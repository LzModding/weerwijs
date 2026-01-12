import json
import os

def ensure_output_dir(path: str):
    os.makedirs(path, exist_ok=True)

def save_json(filepath: str, data: dict):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def ask_int(prompt: str, default: int, min_val: int, max_val: int) -> int:
    raw = input(prompt).strip()
    if raw == "":
        return default
    try:
        v = int(raw)
        if v < min_val or v > max_val:
            print(f"Gebruik een getal tussen {min_val} en {max_val}. Default {default} wordt gebruikt.")
            return default
        return v
    except ValueError:
        print(f"Ongeldig getal. Default {default} wordt gebruikt.")
        return default

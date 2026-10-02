import json
import os

MEMORY_FILE = "data/leads.json"


def save_lead(lead):
    os.makedirs("data", exist_ok=True)

    leads = []

    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

            if isinstance(data, list):
                leads = data
            elif isinstance(data, dict) and data:
                leads = [data]

    leads.append(lead)

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(leads, file, indent=2, ensure_ascii=False)


def load_leads():
    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, list):
        return data

    if isinstance(data, dict) and data:
        return [data]

    return []
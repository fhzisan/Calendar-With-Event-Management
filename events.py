import json
import os

FILE = "events.json"

def load_events():
    if not os.path.exists(FILE):
        return{}
    with open(FILE, "r") as f:
        return json.load(f)

def save_events(events):
    with open(FILE, "w") as f:
        json.dump(events, f, indent=4)

def add_event(date, title):
    events = load_events()
    events.setdefault(date, []).append(title)
    save_events(events)

def get_events(date):
    events = load_events()
    return events.get(date, [])
from openai import tool
import random

@tool
def generate_event() -> str:
    events = [
        "You found a mysterious key.",
        "A dragon blocks your path!",
        "You discovered a hidden cave.",
        "A wizard offers you a spell book.",
        "You fell into a trap!"
    ]
    return random.choice(events)

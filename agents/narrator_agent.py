from openai import agent
from tools.event_tool import generate_event

@agent
class NarratorAgent:
    def run(self, input: str, context):
        if "start" in input.lower():
            return "Your journey begins in a dark forest. What will you do?"
        elif "explore" in input.lower():
            event = generate_event()
            return f"You explore the area. {event}"
        return "Please choose an action like 'explore' or 'fight'."

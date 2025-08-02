from openai import agent

@agent
class ItemAgent:
    def run(self, input: str, context):
        if "inventory" in input.lower():
            return "You have a sword, a health potion, and a map."
        elif "reward" in input.lower():
            return "You earned 50 gold and a magic ring!"
        return "You don’t have any new items."

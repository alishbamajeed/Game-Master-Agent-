from openai import agent
from tools.dice_tool import roll_dice

@agent
class MonsterAgent:
    def run(self, input: str, context):
        if "fight" in input.lower():
            result = roll_dice(20)
            if result > 10:
                return f"You rolled a {result}. You defeated the monster!"
            else:
                return f"You rolled a {result}. The monster injured you!"
        return "No monster here. Try exploring first."

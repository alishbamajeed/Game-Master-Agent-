from openai import tool
import random

@tool
def roll_dice(sides: int = 6) -> int:
    return random.randint(1, sides)

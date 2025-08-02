from agents.narrator_agent import NarratorAgent
from agents.monster_agent import MonsterAgent
from agents.item_agent import ItemAgent

def main():
    print("🎮 Welcome to the Fantasy Adventure Game!")
    print("Type: start | explore | fight | inventory | reward | quit")

    narrator = NarratorAgent()
    monster = MonsterAgent()
    item = ItemAgent()

    while True:
        user_input = input("\n>> ")

        if user_input.lower() in ["quit", "exit"]:
            print("👋 Thanks for playing! Goodbye!")
            break

        # Try each agent one by one
        response = (
            narrator.handle(user_input)
            or monster.handle(user_input)
            or item.handle(user_input)
        )

        print(response or "🤷‍♀️ I didn't understand that command.")

if __name__ == "__main__":
    main()

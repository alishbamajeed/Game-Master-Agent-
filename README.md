# 🎮 Game Master Agent

## 🧠 Description
A multi-agent fantasy game powered by OpenAI Agent SDK.

## 🤖 Agents
- `NarratorAgent` – Guides the story
- `MonsterAgent` – Handles battles using `roll_dice()`
- `ItemAgent` – Manages rewards and inventory

## 🧰 Tools
- `roll_dice()` – Simulates combat
- `generate_event()` – Random events for exploration

## 🔁 Handoff
Depending on user input, the Runner dynamically uses the correct agent.

## ▶️ Run the Game
```bash
python main.py

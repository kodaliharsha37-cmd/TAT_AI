import json
import os

MEMORY_FILE = "memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

def list_memories(memory):
    if not memory:
        return "No memories saved."

    text = "Saved memories:\n"

    for key in memory:
        text += f"• {key}\n"

    return text

def delete_memory(memory, key):
    if key in memory:
        del memory[key]
        return f"Deleted '{key}'."

    return "Memory not found."

# ==========================================
# TAT AI v1.0
# Main Program
# ==========================================

from memory import (
    load_memory,
    save_memory,
    list_memories,
    delete_memory
)

from search import internet_search
from voice import speak
from personality import get_reply

import time

print("╔══════════════════════════════╗")
print("║       🤖 TAT AI v1.1        ║")
print("║  Privacy First • Truth First║")
print("╚══════════════════════════════╝")

memory = load_memory()

while True:

    print("\n👤 You")
user = input("➜ ").strip()

    if not user:
        continue

    cmd = user.lower()

    # Exit
    if cmd == "exit":
        speak("Bye bro!")
        print("TAT AI: Bye bro! 👋")
        break

    # Time
    elif cmd == "time":
        reply = time.strftime("%H:%M:%S")

    # Date
    elif cmd == "date":
        reply = time.strftime("%d-%m-%Y")

    # Save memory
    elif cmd.startswith("remember "):

        text = user[9:]

        ans = input(
            "Should I remember this forever? (yes/no): "
        ).lower()

        if ans == "yes":

            key = input("Memory name: ")

            memory[key] = text

            save_memory(memory)

            reply = "Done bro! Memory saved."

        else:
            reply = "Okay bro. Not saved."

    # Recall memory
    elif cmd.startswith("what is my "):

        key = user[11:]

        if key in memory:
            reply = memory[key]
        else:
            reply = "I don't remember that."

    # List memories
    elif cmd == "list memories":

        reply = list_memories(memory)

    # Delete memory
    elif cmd.startswith("delete "):

        key = user[7:]

        reply = delete_memory(memory, key)

        save_memory(memory)

    # Internet Search
    elif cmd.startswith("search "):

        query = user[7:]

        reply = internet_search(query)

    # Personality
    else:

        reply = get_reply(user)

    print("\n🤖 TAT AI")
print(reply)
print("────────────────────────────")

    speak(reply)

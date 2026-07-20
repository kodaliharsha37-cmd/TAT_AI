from knowledge import search_knowledge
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
	
PASSWORD = "harsha"

attempts = 3

while attempts > 0:
    pwd = input("🔒 Enter TAT AI Password: ")

    if pwd == PASSWORD:
        print("✅ Access Granted!\n")
        break

    attempts -= 1
    print(f"❌ Wrong Password! Attempts left: {attempts}")

if attempts == 0:
    print("🚫 TAT AI Locked!")
    exit()
print("=" * 40)
print("🤖 TAT AI v1.1")
print("Privacy First | Truth First")
print("=" * 40)

memory = load_memory()

while True:

    print("\n👤 You")
    user = input("➜ ").strip()

    if not user:
        continue

    cmd = user.lower()

    # Exit
    if cmd == "exit":
        reply = "Bye bro! 👋"
        print("\n🤖 TAT AI")
        print(reply)
        speak(reply)
        break

    # Time
    elif cmd == "time":
        reply = time.strftime("%H:%M:%S")

    # Date
    elif cmd == "date":
        reply = time.strftime("%d-%m-%Y")
    # Remember
    elif cmd.startswith("remember "):
        text = user[9:].strip()

        ans = input("🤖 TAT AI\nShould I remember this forever? (yes/no): ")

        if ans.lower() == "yes":
            name = input("Memory name: ")
            memory[name] = text
            save_memory(memory)
            reply = "✅ Memory saved."
        else:
            reply = "👍 Okay bro. Nenu permanent ga save cheyyanu."
    # List Memories
    elif cmd == "list memories":
        if memory:
            reply = "🧠 Saved Memories:\n\n"
            for key, value in memory.items():
                reply += f"{key}: {value}\n"
        else:
            reply = "Bro, memories emi levu."
    # Delete Memory
    elif cmd.startswith("delete memory "):
        name = user[14:].strip()

    # Help
    elif cmd == "help":
        reply = """
Available Commands

help
time
date
remember <text>
list memories
delete memory
search <question>
exit
"""

    # Internet Search
    elif cmd.startswith("search "):
        question = user[7:].strip()

        ans = input(
            "🌐 TAT AI\n"
            "I need internet to answer this.\n"
            "Allow internet search? (yes/no): "
        )

        if ans.lower() == "yes":
            reply = internet_search(question)
        else:
            reply = "👍 Okay bro. Nenu offline mode lone untanu."



    else:
        print("🧠 Thinking...")

        steps = [
            ("🧠 Thinking...", 20),
            ("📚 Analyzing...", 40),
            ("🗂️ Checking Memory...", 60),
            ("⚡ Generating Answer...", 80),
            ("✅ Done!", 100)
        ]

        for text, percent in steps:
            bar = "█" * (percent // 10) + "░" * (10 - percent // 10)
            print(f"\r{text}")
            print(f"[{bar}] {percent}%")
            time.sleep(0.4)

        reply = search_knowledge(user)

        if reply is None:
            reply = get_reply(user)

        print("\n🤖 TAT AI")
        print(reply)
        speak(reply)

def get_reply(user):
    text = user.lower().strip()

    # Greetings
    if text in ["hi", "hello", "hey"]:
        return "Hello bro! 👋"

    # About TAT AI
    elif "who are you" in text:
        return "I am TAT AI. I think first and search only when needed."

    # Own Thinking
    elif "why" in text:
        return "Let me think... Based on what I know, there may be several reasons."

    elif "how" in text:
        return "Let me analyze it step by step before answering."

    elif "what" in text:
        return "Let me think about that."

    # Unknown
    return (
        "I don't know the complete answer yet. "
        "Would you like me to search the internet? (yes/no)"
    )

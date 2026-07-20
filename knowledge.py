knowledge = {
    "ai": "Artificial Intelligence is the ability of computers to learn, reason, and solve problems.",
    "python": "Python is a simple and powerful programming language.",
    "earth": "Earth is the third planet from the Sun.",
    "sky": "The sky appears blue because the atmosphere scatters blue light more than other colors.",
    "tat ai": "TAT AI is an AI project focused on Own Thinking, Privacy First, and Truth First."
}

def search_knowledge(question):
    text = question.lower()

    for key, value in knowledge.items():
        if key in text:
            return value

    return None

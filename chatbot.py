"""
CodeAlpha Python Internship - Task 4: Basic Chatbot
A simple rule-based chatbot that responds to predefined inputs.
Concepts used: if-elif, functions, loops, input/output.
"""

import random

# Mapping of keywords/phrases to possible responses
RESPONSES = {
    "hello": ["Hi!", "Hello there!", "Hey! How can I help you?"],
    "hi": ["Hi!", "Hello!"],
    "how are you": ["I'm fine, thanks! How about you?", "Doing great, thanks for asking!"],
    "what is your name": ["I'm a simple rule-based chatbot!", "You can call me CodeBot."],
    "help": ["I can chat about basic things. Try saying hello, asking how I am, or say bye to exit."],
    "bye": ["Goodbye!", "See you later!", "Bye! Have a great day!"],
}

EXIT_KEYWORDS = ["bye", "exit", "quit"]


def get_response(user_input):
    """Match user input against known keywords and return a response."""
    text = user_input.lower().strip()

    for keyword, replies in RESPONSES.items():
        if keyword in text:
            return random.choice(replies)

    return "Sorry, I didn't understand that. Try saying 'help' to see what I can do."


def chat():
    print("Chatbot: Hi! I'm a simple chatbot. Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")

        if not user_input.strip():
            print("Chatbot: Please type something.\n")
            continue

        response = get_response(user_input)
        print(f"Chatbot: {response}\n")

        if any(word in user_input.lower() for word in EXIT_KEYWORDS):
            break


if __name__ == "__main__":
    chat()

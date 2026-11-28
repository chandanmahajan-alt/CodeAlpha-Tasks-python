"""CodeAlpha Python Internship - Task 4: Basic Chatbot

A simple rule-based chatbot using if-elif, functions and a loop.
"""


def get_response(user_input):
    """Return (reply, should_exit) for the given user message."""
    text = user_input.strip().lower()

    if text in ("hello", "hi", "hey"):
        return "Hi!", False
    elif text in ("how are you", "how are you?"):
        return "I'm fine, thanks!", False
    elif text in ("what is your name", "what's your name", "who are you"):
        return "I'm CodeAlpha Bot, a simple rule-based chatbot.", False
    elif text in ("help", "what can you do"):
        return "Try saying: hello, how are you, what is your name, or bye.", False
    elif text in ("thanks", "thank you"):
        return "You're welcome!", False
    elif text in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye!", True
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can do.", False


def main():
    print("CodeBot: Hi! Say 'hello', 'how are you' or 'bye'.")
    while True:
        user_input = input("You: ")
        reply, should_exit = get_response(user_input)
        print("CodeBot:", reply)
        if should_exit:
            break


if __name__ == "__main__":
"""CodeAlpha Python Internship - Task 4: Basic Chatbot

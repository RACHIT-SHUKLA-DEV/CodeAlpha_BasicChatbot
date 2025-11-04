# ---------- Basic Rule-Based Chatbot ----------

def chatbot_response(user_input):
    """Return a chatbot response based on user input."""
    user_input = user_input.lower()  # convert to lowercase for easy comparison

    if "hello" in user_input or "hi" in user_input:
        return "Hi there! 👋"
    elif "how are you" in user_input:
        return "I'm just a bunch of Python code, but I'm doing great! 😊"
    elif "your name" in user_input:
        return "I'm PyBot — your friendly chatbot assistant 🤖"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day! 👋"
    elif "help" in user_input:
        return "Sure! You can ask me things like 'your name', 'how are you', or say 'bye' to exit."
    elif "time" in user_input:
        from datetime import datetime
        return f"The current time is {datetime.now().strftime('%I:%M %p')} ⏰"
    elif "date" in user_input:
        from datetime import date
        return f"Today's date is {date.today().strftime('%B %d, %Y')} 📅"
    elif "thanks" in user_input or "thank you" in user_input:
        return "You're welcome! 😊"
    elif "joke" in user_input:
        return "Why did the computer show up late to work? It had a hard drive! 😂"
    else:
        return "Sorry, I didn’t understand that. Can you try something else?"

# ---------- Chat Loop ----------
print("🤖 PyBot: Hello! Type 'bye' to exit.\n")

while True:
    user_message = input("You: ")

    if user_message.lower() in ["bye", "goodbye"]:
        print("🤖 PyBot: Goodbye! 👋")
        break

    response = chatbot_response(user_message)
    print("🤖 PyBot:", response)

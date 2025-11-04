🧠 Basic Rule-Based Chatbot (PyBot)

A simple rule-based chatbot built using Python that responds to user inputs like greetings, questions, and simple commands such as asking for time, date, or a joke.

🚀 Features

Responds to greetings like “hello”, “hi”, etc.

Tells you the current time ⏰ and date 📅

Shares a funny joke 😂

Provides help instructions on what you can ask

Ends chat when user types “bye” or “goodbye”

Handles unknown inputs gracefully

🧩 How It Works

The chatbot uses a rule-based approach, meaning it checks for specific keywords in the user's input and responds accordingly. For example:

if "hello" in user_input or "hi" in user_input: return "Hi there! 👋"

It continuously runs inside a while loop until the user types bye or goodbye.

🛠️ Technologies Used

Python 3.x

datetime module (for time and date functions)

📂 Project Structure

chatbot/ │ ├── chatbot.py # Main chatbot program └── README.md # Project documentation

▶️ How to Run

Download or copy the chatbot.py file.

Open a terminal or command prompt in the same directory.

Run the chatbot using:

python chatbot.py

Start chatting! Example:
🤖 PyBot: Hello! Type 'bye' to exit.

You: hello 🤖 PyBot: Hi there! 👋

You: tell me a joke 🤖 PyBot: Why did the computer show up late to work? It had a hard drive! 😂

💬 Example Commands

Command Response Example

hello Hi there! 👋 how are you I'm just a bunch of Python code, but I'm doing great! 😊 your name I'm PyBot — your friendly chatbot assistant 🤖 time The current time is 10:30 AM ⏰ date Today's date is October 28, 2025 📅 joke Why did the computer show up late to work? It had a hard drive! 😂 bye Goodbye! 👋

🧠 Future Improvements

Add AI-based responses using NLP libraries like nltk or transformers

Implement a GUI interface using Tkinter or Streamlit

Store and recall previous conversations

👨‍💻 Author

Rachit Shukla|📘 BCA  Student | Python Developer


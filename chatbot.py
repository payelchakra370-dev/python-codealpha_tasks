
import random
from datetime import datetime

def get_response(message):

    message = message.lower().strip()

    # Greetings
    if message in ["hello", "hi", "hey", "good morning", "good evening"]:
        return random.choice([
            "Hello! How can I help you?",
            "Hi! Nice to meet you.",
            "Hey! How are you today?"
        ])

    # How are you
    elif "how are you" in message:
        return "I'm fine, thanks for asking! How are you?"

    # Name
    elif "your name" in message:
        return "I'm CodeAlpha Bot, your Python chatbot."

    # Creator
    elif "who created you" in message:
        return "I was created using Python programming."

    # What can you do
    elif "what can you do" in message or "help" in message:
        return "I can answer common questions, tell jokes, and chat with you."

    # Python
    elif "what is python" in message:
        return "Python is a popular programming language used for AI, web development, automation and data science."

    # Artificial Intelligence
    elif "what is ai" in message or "artificial intelligence" in message:
        return "Artificial Intelligence is a technology that allows computers to perform tasks that normally require human intelligence."

    # Computer
    elif "what is computer" in message:
        return "A computer is an electronic device that processes data and produces information."

    # Education
    elif "what is education" in message:
        return "Education helps people gain knowledge, skills and confidence."

    # Programming
    elif "what is programming" in message:
        return "Programming is the process of writing instructions that tell a computer what to do."

    # Time
    elif "time" in message:
        return "Current time is " + datetime.now().strftime("%I:%M %p")

    # Date
    elif "date" in message:
        return "Today's date is " + datetime.now().strftime("%d-%m-%Y")

    # Jokes
    elif "joke" in message:
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the computer go to the doctor? Because it had a virus!",
            "Why was the Python programmer happy? Because everything was working!"
        ])

    # Thanks
    elif "thank you" in message or "thanks" in message:
        return "You're most welcome!"

    # Feeling
    elif "i am fine" in message or "i am good" in message:
        return "That's great! I'm happy to hear that."

    elif "i am sad" in message:
        return "I'm sorry to hear that. I hope things get better for you."

    # Goodbye
    elif message in ["bye", "exit", "quit"]:
        return "Goodbye! Have a nice day."

    # Default response
    else:
        return "Sorry, I don't understand that question yet. Please try another question."


def start_chatbot():

    print("\n================================")
    print("   Welcome to CodeAlpha Chatbot")
    print("================================")

    print("Type 'bye' to end the conversation.")

    while True:

        user_message = input("\nYou: ")

        response = get_response(user_message)

        print("Bot:", response)

        if user_message.lower().strip() in ["bye", "exit", "quit"]:
            break


if __name__ == "__main__":
    start_chatbot()

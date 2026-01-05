"""
Project: Rule-Based Conversational Chatbot
Author: Monika Jose
Description: A polite and professional chatbot using predefined rules and
pattern matching to simulate natural conversation.
"""

import re
import random
from datetime import datetime

def detect_intent(message):
    intents = {
        "greeting": r"\b(hi|hello|hey|good morning|good evening)\b",
        "help": r"\b(help|support|assist)\b",
        "time": r"\b(time|current time|clock)\b",
        "name": r"\b(my name|what is my name)\b",
        "exit": r"\b(exit|bye|goodbye|quit)\b"
    }

    for intent, pattern in intents.items():
        if re.search(pattern, message):
            return intent
    return "unknown"


def start_chatbot():
    print("🤖 Chatbot: Hello! Welcome 😊")
    print("🤖 Chatbot: May I know your name, please?")

    user_name = input("You: ").strip().title()
    print(f"\n🤖 Chatbot: It’s a pleasure to meet you, {user_name} 🌸")
    print("🤖 Chatbot: How may I assist you today?\n")

    while True:
        user_input = input("You: ").lower()
        intent = detect_intent(user_input)

        if intent == "greeting":
            responses = [
                f"Hello {user_name}! I hope you’re doing well today 😊",
                f"Hi {user_name}! How can I assist you?",
                f"Greetings {user_name}! It’s nice to hear from you 🌼"
            ]
            print("🤖 Chatbot:", random.choice(responses))

        elif intent == "help":
            print("🤖 Chatbot: Certainly! I can help you with the following:")
            print(" • Friendly conversation")
            print(" • Telling the current time")
            print(" • Remembering your name")
            print(" • Ending the chat politely")

        elif intent == "time":
            time_now = datetime.now().strftime("%I:%M %p")
            print(f"🤖 Chatbot: The current time is {time_now} ⏰")

        elif intent == "name":
            print(f"🤖 Chatbot: Your name is {user_name} 🌷")

        elif intent == "exit":
            print(f"\n🤖 Chatbot: Thank you for your time, {user_name} 😊")
            print("🤖 Chatbot: Wishing you a wonderful day ahead 🌟")
            print("🤖 Chatbot: Goodbye!")
            break

        else:
            print("🤖 Chatbot: I’m sorry 🌸 I didn’t fully understand that.")
            print("🤖 Chatbot: Could you please rephrase your message?")

# Run chatbot
start_chatbot()

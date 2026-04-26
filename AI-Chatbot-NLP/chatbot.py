
import random

responses = {
    "hello": ["Hi", "Hello"],
    "how are you": ["I am good", "Doing well"],
    "bye": ["Goodbye", "See you"]
}

def chatbot(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return "I do not understand"

while True:
    user = input("You: ")
    if user == "exit":
        break
    print("Bot:", chatbot(user))

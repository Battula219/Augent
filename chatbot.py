import random

print("ChatBot: Hello! Type 'bye' to exit.\n")

responses = {
    "hello": ["Hi!","hi!", "Hello!", "Hey there!"],
    "how are you": ["I'm good 😄, what about you!", "Doing great!, what about you!", "All good! , what about you!"],
    "your name": ["I'm a Python ChatBot 🤖"],
    "help": ["Sure! Tell me your problem."],
}

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("ChatBot: Goodbye! 👋")
        break

    found = False
    for key in responses:
        if key in user_input:
            print("ChatBot:", random.choice(responses[key]))
            found = True
            break

    if not found:
        print("ChatBot: Sorry, I didn't understand that.")
    
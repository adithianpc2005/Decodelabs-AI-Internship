print("Welcome to AI Chatbot")

while True:
    message = input("You: ").lower()

    responses = {
        "hello": "Hi! Nice to meet you.",
        "how are you": "I am doing great!",
        "what is your name": "I am an AI Chatbot."
    }

    if message == "bye":
        print("Bot: Goodbye!")
        break

    elif message in responses:
        print("Bot:", responses[message])

    else:
        print("Bot: Please ask another question.")
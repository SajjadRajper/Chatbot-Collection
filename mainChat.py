def chatbot():
    print("Chatbot: Hello! I'm your assistant. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ['hi', 'hello']:
            print("Chatbot: Hello! How can I help you?")
        elif user_input in ['how are you?', 'how are you']:
            print("Chatbot: I'm just a bunch of code, but I'm doing great!")
        elif user_input in ['what is your name?', 'what’s your name?', 'name?']:
            print("Chatbot: I'm a rule-based chatbot created by you!")
        elif user_input in ['bye', 'exit', 'quit']:
            print("Chatbot: Goodbye! Have a nice day.")
            break
        else:
            print("Chatbot: I'm sorry, I don't understand that.")


# Run the chatbot
chatbot()

def chatbot():
    print("=== Simple Chatbot ===")
    print("Type 'by' to exit.")

    while True:
        user_input = input("You: ").lower()
        if user_input == "hello":
            print("Bot: Hi!")
        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user_input == "what is your name":
            print("Bot: I am a Python chatbot.")
        elif user_input == "by":
            print("Bot: Goodby!")
            break
        else:
            print("Bot: Sorry, I don't understand.")
chatbot()

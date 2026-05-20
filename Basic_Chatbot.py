print("Simple Chatbot")
print("Type 'bye' to exit the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hello",'hi','hey']:
        print("Bot: Hi!")

    elif user_input == "how are you":
        print("Bot: I'm fine, thanks!")

    elif user_input == "what is your name":
        print("Bot: I am a Python chatbot.")

    elif user_input in ["bye",'see you','tata']:
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")

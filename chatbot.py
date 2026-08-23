print("Hello! I am your chatbot.")
print("Type 'bye' to exit.")
while True:
    user = input("You: ").lower().strip()
    if user == "hello":
        print("Bot: Hello! Nice to meet you.")
    elif user == "how are you":
        print("Bot: I am doing great! How are you?")
    elif user == "what is your name":
        print("Bot: My name is Python Chatbot.")
    elif user == "i am happy":
        print("Bot: That's wonderful! Keep smiling!")
    elif user == "i am sad":
        print("Bot: I am sorry you're feeling down. I hope your day gets better.")
    elif user == "i am bored":
        print("Bot: Let's chat! Ask me something interesting.")
    elif user == "do you like python":
        print("Bot: Of course! Python is the language that brought me to life!")
    elif user == "who created you":
        print("Bot: I was created using Python.")
    elif user == "what can you do":
        print("Bot: I can chat with you and answer some simple questions.")
    elif user == "what is python":
        print("Bot: Python is a popular programming language used for many applications.")
    elif user == "are you a robot":
        print("Bot: Yes! I am a simple Python-based chatbot.")
    elif user == "what is your purpose":
        print("Bot: My purpose is to have simple conversations with users.")
    elif user == "tell me a joke":
        print("Bot: Why do programmers use dark mode? Because light attracts bugs!")
    elif user == "thankyou" or user == "thank you":
        print("Bot: You're welcome!")
    elif user == "good morning":
        print("Bot: Good morning! Have a nice day!")
    elif user == "good afternoon":
        print("Bot: Good afternoon! How is your day going?")
    elif user == "good evening":
        print("Bot: Good evening! Hope you're having a great day!")
    elif user == "what time is it":
        print("Bot: I can show you the current time.")
    elif user == "what is today's date":
        print("Bot: I can show you today's date.")
    elif user == "help me":
        print("Bot: Sure! Try asking me about Python, my purpose, or tell me to tell you a joke.")
    elif user == "which language is best":
        print("Bot: Python is a great language for beginners.")
    elif user == "motivate me":
        print("Bot: Believe in yourself and keep taking steps forward!")
    elif user == "do you have friends":
        print("Bot: Other chatbots would probably be my AI friends!")
    elif user == "are you smart":
        print("Bot: I am learning! My intelligence depends on how I was programmed.")
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break
    else:
        print("Bot: Sorry, I don't understand that.")

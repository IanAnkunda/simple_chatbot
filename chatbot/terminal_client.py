"""Terminal chatbot client"""
from chatbot.bot import create_chatbot

def main():
    bot = create_chatbot()
    print("Simple Q&A Chatbot (type 'quit' to exit)\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("Bot: Goodbye!")
            break
        print("Bot:", bot.get_response(user_input))

if __name__ == "__main__":
    main()

from chatbot import Chatbot


def main():

    bot = Chatbot()

    print("=" * 45)
    print("       IntelliChat AI Assistant")
    print("=" * 45)
    print("Type 'exit' to quit.")
    print("Type 'clear' to reset conversation.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if question.lower() == "clear":
            bot.clear_history()
            print("Conversation cleared.")
            continue

        if not question:
            print("Please enter a message.")
            continue

        try:
            answer = bot.chat(question)
            print("AI:", answer)

        except Exception:
            print("Unable to generate a response. Please try again.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("Startup failed. Check your configuration.")
    except KeyboardInterrupt:
        print("\nGoodbye!")
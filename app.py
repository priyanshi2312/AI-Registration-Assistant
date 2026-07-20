from chatbot import ChatBot
from registration import Registration


def main():

    bot = ChatBot()

    print("=" * 50)
    print("🤖 AI Registration Assistant")
    print("Type 'exit' anytime to quit.")
    print("=" * 50)

    while True:

        user_input = input("\nYou : ")

        if user_input.lower() == "exit":
            print("Bot : Goodbye! Have a nice day. 👋")
            break

        intent = bot.predict_intent(user_input)

        response = bot.get_response(intent)

        print("Bot :", response)

        if intent == "register":

            registration = Registration()

            registration.start_registration()


if __name__ == "__main__":
    main()
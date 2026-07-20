import json
import random
import pickle

from utils.preprocess import preprocess_text


class ChatBot:

    def __init__(self):

        # Load trained model
        with open("models/intent_model.pkl", "rb") as file:
            self.model = pickle.load(file)

        # Load TF-IDF vectorizer
        with open("models/vectorizer.pkl", "rb") as file:
            self.vectorizer = pickle.load(file)

        # Load intents
        with open("data/intents.json", "r", encoding="utf-8") as file:
            self.intents = json.load(file)    

    def predict_intent(self, message):

        cleaned_message = " ".join(preprocess_text(message))

        vector = self.vectorizer.transform([cleaned_message])

        prediction = self.model.predict(vector)

        return prediction[0]

    def get_response(self, intent):

        for item in self.intents["intents"]:

            if item["tag"] == intent:

                return random.choice(item["responses"])

        return "Sorry, I didn't understand that."

    def reply(self, message):

        intent = self.predict_intent(message)

        response = self.get_response(intent)

        return response
    


if __name__ == "__main__":

    bot = ChatBot()

    while True:

        message = input("You : ")

        if message.lower() == "exit":
            print("Bot : Goodbye!")
            break

        print("Bot :", bot.reply(message))
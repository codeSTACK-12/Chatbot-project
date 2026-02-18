import string

# Predefined data given to the chatbot
responses = {
    "greeting": "Hello! How can I assist you today?",
    "order_status": "Please provide your order ID to check the status.",
    "return_policy": "You can return products within 10 days of delivery.",
    "working_hours": "Our customer service is available from 9 AM to 6 PM, Monday to Saturday.",
    "contact": "You can contact us at support@company.com or call 1800-123-456.",
    "goodbye": "Thank you for contacting us. Have a great day!"
}

# Keywords to recognise 
intents = {
    "greeting": ["hello", "hi", "hey"],
    "order_status": ["order", "status", "track"],
    "return_policy": ["return", "refund", "replace"],
    "working_hours": ["hours", "time", "working"],
    "contact": ["contact", "email", "phone", "call"],
    "goodbye": ["bye", "exit", "quit"]
}

def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text.split()

def identify_intent(tokens):
    for intent, keywords in intents.items():
        for word in tokens:
            if word in keywords:
                return intent
    return None

def chatbot():
    print("🤖 Customer Service Chatbot")
    print("Type 'exit' to end the conversation\n")

    while True:
        user_input = input("You: ")
        tokens = preprocess(user_input)
        intent = identify_intent(tokens)

        if intent:
            print("Bot:", responses[intent])
            if intent == "goodbye":
                break
        else:
            print("Bot: I'm sorry, I didn't understand that. Can you please rephrase?")

if __name__ == "__main__":
    chatbot()

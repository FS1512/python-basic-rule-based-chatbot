import re

def process_input(text):

    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)

    return text

def get_response(user_input):

    processed_input = process_input(user_input)

    if any(word in processed_input for word in ["hello", "hi", "hey"]):
        return "Hello! I am a simple rule-based bot. How can I help you today?"
    
    elif any(word in processed_input for word in ['how are you', 'hows it going']):
        return "I am a Python script, so I don't have feelings, but I'm running perfectly!"
    
    elif 'your name' in processed_input:
        return "I don't have a name, I am just a series of if-else statements."
    
    elif any(word in processed_input for word in ['thank you', 'thanks']):
        return "You're welcome! Let me know if you have other questions."
    
    elif 'python' in processed_input and 'best' in processed_input:
        return "Python is excellent for web development (Flask/Django) and data science (Pandas/NumPy)!"
    
    elif 'help' in processed_input or 'problem' in processed_input:
        return "I can help with basic queries. Try asking about my function or purpose."
    
    elif 'function' in processed_input or 'purpose' in processed_input:
        return "My function is to demonstrate basic text processing and control flow in Python."
    
    else:
        return "Hmm, I don't have a specific rule for that. Try asking me about Python or my name."
    

def start_chatbot():
    print("-"*40)
    print("CHATBOT: Hello! I am ready to chat. Type 'quit' or 'bye' to exit.")
    print("-"*40)

    while True:
        user_input = input("YOU: ")

        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("CHATBOT: Goodbye! Come back soon.")
            break

        response = get_response(user_input)
        print(f"CHATBOT: {response}")

if __name__ == "__main__":
    start_chatbot()
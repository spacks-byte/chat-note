import ollama

# Configure Ollama client with longer timeout
client = ollama.Client(host='http://localhost:11434', timeout=60.0)

def chat_with_ai(message):
    try:
        response = client.chat(model='llama3.2:latest', messages=[
            {
                'role': 'user',
                'content': message,
            },
        ])
        return response['message']['content']
    except Exception as e:
        print(f"Error calling Ollama: {e}")
        return f"Sorry, I encountered an error: {e}"

# Test it out
if __name__ == "__main__":
    print("AI Tutor ready! Ask about anything.")
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() == 'quit':
                break
            print("AI:", chat_with_ai(user_input))
        except Exception as e:
            print(f"An error occurred: {e}")
            break

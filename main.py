from openai import OpenAI
from dotenv import load_dotenv
import os

# Load API key from .env file
load_dotenv()

# Connect to OpenAI
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

print("=" * 40)
print("       PYTHON AI CHATBOT")
print("=" * 40)

print("Hello! I am your AI assistant.")
print("Ask me anything. Type 'exit' to quit.")

# Store conversation history
conversation = []

while True:

    # Get user input
    user_input = input("\nYou: ")

    # Exit condition
    if user_input.lower() == "exit":
        print("\nChatbot: Goodbye! Have a nice day.")
        break

    # Add user message
    conversation.append({
        "role": "user",
        "content": user_input
    })

    try:
        # Generate AI response
        response = client.responses.create(
            model="gpt-6.3-astra",
            instructions="You are a friendly and helpful AI assistant. Give clear and simple answers.",
            input=conversation
        )

        # Get chatbot response
        bot_reply = response.output_text

        print("\nChatbot:", bot_reply)

        # Store chatbot response
        conversation.append({
            "role": "assistant",
            "content": bot_reply
        })

    except Exception as e:
        print("\nError:", e)
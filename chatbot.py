"""
Simple Command-Line Chatbot using Azure OpenAI
================================================
This chatbot uses Azure's GPT-5-mini model to have conversations with you.
It remembers the last 20 messages to keep context in the conversation.

Created for high school students learning about AI and programming!
"""

# Import the necessary libraries
from openai import AzureOpenAI  # Azure's OpenAI SDK
import os  # For accessing environment variables
from dotenv import load_dotenv  # For loading .env file

# Load environment variables from .env file
# This keeps our API keys safe and separate from our code
load_dotenv()

# Initialize the Azure OpenAI client
# This creates a connection to Azure's AI services
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),  # Your secret API key
    api_version="2024-02-15-preview",  # The version of the API we're using
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")  # The URL to Azure's service
)

# Get the deployment name (this is the specific AI model we're using)
DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

# This is the maximum number of messages to remember
# We keep 20 messages (10 from you, 10 from the AI) plus the system message
MAX_HISTORY = 21  # 1 system message + 20 conversation messages

# Initialize the conversation history
# This list will store all messages in our conversation
conversation_history = [
    {
        "role": "system",
        "content": "You are a helpful, friendly AI assistant. You're talking to a high school student who is learning about AI and programming. Be encouraging, clear, and make explanations easy to understand."
    }
]


def add_message_to_history(role, content):
    """
    Adds a new message to the conversation history.

    Parameters:
    - role: Either "user" (for your messages) or "assistant" (for AI responses)
    - content: The actual text of the message
    """
    # Create a message dictionary
    message = {"role": role, "content": content}

    # Add the message to our history
    conversation_history.append(message)

    # Keep only the last MAX_HISTORY messages
    # We always keep the first message (system message), then the most recent ones
    if len(conversation_history) > MAX_HISTORY:
        # Keep the system message (index 0) and the most recent messages
        conversation_history[:] = [conversation_history[0]] + conversation_history[-(MAX_HISTORY-1):]


def get_ai_response(user_message):
    """
    Sends your message to the AI and gets a response.

    Parameters:
    - user_message: What you typed

    Returns:
    - The AI's response as a string
    """
    # Add your message to the history
    add_message_to_history("user", user_message)

    try:
        # Send the entire conversation history to Azure OpenAI
        # This allows the AI to understand the context of your conversation
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,  # Which AI model to use
            messages=conversation_history,  # All the messages so far
            max_completion_tokens=500  # Maximum length of the response
        )

        # Extract the AI's response from the API response
        ai_message = response.choices[0].message.content

        # Add the AI's response to the history
        add_message_to_history("assistant", ai_message)

        # Return the response
        return ai_message

    except Exception as e:
        # If something goes wrong, return an error message
        return f"Sorry, I encountered an error: {str(e)}"


def clear_history():
    """
    Clears the conversation history (except the system message).
    This gives you a fresh start while keeping the AI's personality.
    """
    global conversation_history
    # Keep only the system message (the first one)
    conversation_history = [conversation_history[0]]
    print("\n✓ Conversation history cleared!\n")


def main():
    """
    The main function that runs the chatbot.
    This creates a loop that keeps asking for your input.
    """
    print("=" * 60)
    print("Welcome to Your AI Chatbot!")
    print("=" * 60)
    print("\nChatbot is ready! Type 'quit' or 'exit' to end the conversation.")
    print("Type 'clear' to clear the conversation history.")
    print()

    # Main conversation loop
    while True:
        # Get input from the user
        user_input = input("You: ").strip()

        # Check if the user wants to quit
        if user_input.lower() in ['quit', 'exit']:
            print("\nThanks for chatting! Goodbye! 👋\n")
            break

        # Check if the user wants to clear history
        if user_input.lower() == 'clear':
            clear_history()
            continue

        # Skip empty messages
        if not user_input:
            continue

        # Get the AI's response
        print("\nAI: ", end="", flush=True)
        response = get_ai_response(user_input)
        print(response)
        print()  # Empty line for better readability


# This is the entry point of the program
# When you run "python chatbot.py", this is what executes
if __name__ == "__main__":
    main()

# 🚀 MORE CHALLENGES: Level Up Your Chatbot!

Ready to transform your basic chatbot into something AMAZING? This guide has **8 awesome projects** with code examples and hints!

## How to Use This Guide

1. **Pick a project** that sounds cool to you
2. **Try it yourself first** - struggle is how you learn!
3. **Use the hints** when you're stuck
4. **Experiment and break things** - that's how you discover new ideas!
5. **Combine projects** for an epic final creation

**Remember:** There's no "right" way to do these. If your code works, you nailed it! 🎉

---

## Project 1: Conversation Saver 💾

### Hint 1: Saving to JSON
Python's `json` module makes saving data easy:

```python
import json
from datetime import datetime

def save_conversation(filename):
    """Save the conversation history to a JSON file"""
    # Create a data structure with metadata
    save_data = {
        "timestamp": datetime.now().isoformat(),
        "messages": conversation_history,
        "message_count": len(conversation_history)
    }

    # Write to file
    with open(f"conversations/{filename}.json", "w") as f:
        json.dump(save_data, f, indent=2)

    print(f"✓ Conversation saved to {filename}.json")
```

### Hint 2: Loading from JSON
```python
def load_conversation(filename):
    """Load a conversation history from a JSON file"""
    global conversation_history

    try:
        with open(f"conversations/{filename}.json", "r") as f:
            save_data = json.load(f)

        conversation_history = save_data["messages"]
        print(f"✓ Loaded conversation from {save_data['timestamp']}")
        print(f"  ({save_data['message_count']} messages)")
    except FileNotFoundError:
        print(f"❌ No conversation found with name: {filename}")
```

### Hint 3: Listing Saved Conversations
```python
import os

def list_conversations():
    """List all saved conversations"""
    if not os.path.exists("conversations"):
        print("No saved conversations yet!")
        return

    files = [f for f in os.listdir("conversations") if f.endswith(".json")]

    if not files:
        print("No saved conversations yet!")
        return

    print("\n📚 Saved Conversations:")
    for filename in files:
        print(f"  - {filename[:-5]}")  # Remove .json extension
```

**Don't forget:** Create a `conversations` directory first!

---

## Project 2: Multi-Personality Bot 🎭

### Hint 1: Define Personalities
```python
PERSONALITIES = {
    "default": {
        "name": "Friendly Assistant",
        "system_message": "You are a helpful, friendly AI assistant..."
    },
    "pirate": {
        "name": "Captain Chatbot",
        "system_message": "You are a friendly pirate. Speak like a pirate, use phrases like 'ahoy', 'matey', and 'arr'. Be helpful but stay in character!"
    },
    "teacher": {
        "name": "Professor Bot",
        "system_message": "You are a patient, encouraging teacher. Explain concepts clearly, use examples, and always encourage learning."
    },
    "poet": {
        "name": "The Bard",
        "system_message": "You are a poetic AI who loves to speak in rhymes and metaphors. Be creative and artistic in your responses."
    }
}
```

### Hint 2: Switching Personalities
```python
current_personality = "default"

def switch_personality(personality_key):
    """Switch to a different personality"""
    global current_personality, conversation_history

    if personality_key not in PERSONALITIES:
        print(f"❌ Unknown personality. Try: {', '.join(PERSONALITIES.keys())}")
        return

    current_personality = personality_key
    personality = PERSONALITIES[personality_key]

    # Reset conversation with new system message
    conversation_history = [{
        "role": "system",
        "content": personality["system_message"]
    }]

    print(f"✓ Switched to: {personality['name']}")
```

### Hint 3: Update Your Main Loop
```python
# In your main() function
if user_input.startswith('/personality '):
    personality_name = user_input.split(' ', 1)[1]
    switch_personality(personality_name)
    continue
```

---

## Project 3: Smart Command Handler 🤖

### Hint 1: Command Router
```python
def handle_command(command):
    """Route commands to the appropriate handler"""
    parts = command.split()
    cmd = parts[0].lower()

    if cmd == '/help':
        show_help()
    elif cmd == '/stats':
        show_stats()
    elif cmd == '/history':
        num = int(parts[1]) if len(parts) > 1 else 10
        show_history(num)
    elif cmd == '/export':
        filename = parts[1] if len(parts) > 1 else "conversation"
        export_conversation(filename)
    else:
        print(f"❌ Unknown command: {cmd}")
        print("   Type /help to see available commands")
```

### Hint 2: Statistics Function
```python
def show_stats():
    """Show conversation statistics"""
    # Don't count the system message
    messages = conversation_history[1:]

    user_messages = [m for m in messages if m["role"] == "user"]
    ai_messages = [m for m in messages if m["role"] == "assistant"]

    total_words = sum(len(m["content"].split()) for m in messages)
    avg_user_length = sum(len(m["content"].split()) for m in user_messages) / max(len(user_messages), 1)
    avg_ai_length = sum(len(m["content"].split()) for m in ai_messages) / max(len(ai_messages), 1)

    print("\n📊 Conversation Statistics")
    print("=" * 40)
    print(f"Total messages: {len(messages)}")
    print(f"Your messages: {len(user_messages)}")
    print(f"AI messages: {len(ai_messages)}")
    print(f"Total words: {total_words}")
    print(f"Avg user message length: {avg_user_length:.1f} words")
    print(f"Avg AI message length: {avg_ai_length:.1f} words")
    print("=" * 40 + "\n")
```

---

## Project 4: Response Streaming ⚡

### Hint: Streaming Responses
```python
def get_ai_response_streaming(user_message):
    """Get AI response with streaming (shows text as it arrives)"""
    add_message_to_history("user", user_message)

    try:
        print("\nAI: ", end="", flush=True)

        # Create streaming request
        stream = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=conversation_history,
            max_completion_tokens=500,
            stream=True  # Enable streaming!
        )

        full_response = ""

        # Process each chunk as it arrives
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                content = chunk.choices[0].delta.content
                print(content, end="", flush=True)
                full_response += content

        print()  # New line after response

        # Add complete response to history
        add_message_to_history("assistant", full_response)

    except Exception as e:
        print(f"\nSorry, I encountered an error: {str(e)}")
```

---

## Project 5: Context Enhancement 📚

### Hint: Loading File Context
```python
def load_file_context(filename):
    """Load a file's content into the conversation context"""
    try:
        with open(filename, 'r') as f:
            content = f.read()

        # Add file content as a user message
        context_message = f"I'm providing you with the contents of a file. Please read it and be ready to answer questions about it:\n\n{content}"
        add_message_to_history("user", context_message)

        # Get acknowledgment from AI
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=conversation_history,
            max_completion_tokens=100
        )

        ai_message = response.choices[0].message.content
        add_message_to_history("assistant", ai_message)

        print(f"✓ Loaded {filename} into context")
        print(f"AI: {ai_message}\n")

    except FileNotFoundError:
        print(f"❌ File not found: {filename}")
```

---

## Project 6: Conversation Analytics 📊

### Hint: Tracking Response Times
```python
import time

# Add at the top of your file
response_times = []

def get_ai_response(user_message):
    """Modified to track response time"""
    add_message_to_history("user", user_message)

    start_time = time.time()

    try:
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=conversation_history,
            max_completion_tokens=500
        )

        end_time = time.time()
        response_time = end_time - start_time
        response_times.append(response_time)

        ai_message = response.choices[0].message.content
        add_message_to_history("assistant", ai_message)

        return ai_message

    except Exception as e:
        return f"Sorry, I encountered an error: {str(e)}"

def show_analytics():
    """Show analytics about response times"""
    if not response_times:
        print("No response data yet!")
        return

    avg_time = sum(response_times) / len(response_times)
    min_time = min(response_times)
    max_time = max(response_times)

    print(f"\n⚡ Response Time Analytics")
    print(f"Average: {avg_time:.2f}s")
    print(f"Fastest: {min_time:.2f}s")
    print(f"Slowest: {max_time:.2f}s\n")
```

---

## Project 7: Color and Style 🎨

### Hint: Using Colorama
First, add to requirements.txt:
```
colorama>=0.4.6
```

Then in your code:
```python
from colorama import init, Fore, Back, Style

# Initialize colorama
init()

# In your main loop, instead of plain print:
def print_user_message(message):
    print(f"{Fore.GREEN}You: {Style.RESET_ALL}{message}")

def print_ai_message(message):
    print(f"{Fore.CYAN}AI: {Style.RESET_ALL}{message}")

def print_command_result(message):
    print(f"{Fore.YELLOW}{message}{Style.RESET_ALL}")

def print_error(message):
    print(f"{Fore.RED}❌ {message}{Style.RESET_ALL}")

# Example usage:
print_ai_message("Hello! How can I help you?")
print_error("That command doesn't exist!")
```

### Bonus: ASCII Art Header
```python
def print_header():
    print(f"{Fore.CYAN}")
    print("╔════════════════════════════════════════╗")
    print("║       🤖  AI CHATBOT v2.0  🤖         ║")
    print("║      Powered by GPT-5-mini            ║")
    print("╚════════════════════════════════════════╝")
    print(Style.RESET_ALL)
```

---

## Project 8: Rate Limiting & Safety ⚠️

### Hint: Tracking API Calls
```python
import time
from collections import deque

# Track recent API calls (timestamp, estimated tokens)
api_calls = deque()
MAX_CALLS_PER_MINUTE = 10
COST_PER_1K_TOKENS = 0.0001  # Approximate, check Azure pricing

def estimate_tokens(text):
    """Rough estimate: 1 token ≈ 4 characters"""
    return len(text) // 4

def check_rate_limit():
    """Check if we're within rate limits"""
    now = time.time()
    one_minute_ago = now - 60

    # Remove old calls
    while api_calls and api_calls[0][0] < one_minute_ago:
        api_calls.popleft()

    if len(api_calls) >= MAX_CALLS_PER_MINUTE:
        wait_time = 60 - (now - api_calls[0][0])
        print(f"⚠️  Rate limit reached! Please wait {wait_time:.0f} seconds...")
        return False

    return True

def estimate_cost():
    """Estimate total cost so far"""
    total_tokens = sum(tokens for _, tokens in api_calls)
    cost = (total_tokens / 1000) * COST_PER_1K_TOKENS
    return cost, total_tokens

# In your get_ai_response function:
def get_ai_response(user_message):
    if not check_rate_limit():
        return "Please wait before sending another message."

    # ... rest of your code ...

    # After successful call:
    estimated_tokens = estimate_tokens(user_message + ai_message)
    api_calls.append((time.time(), estimated_tokens))
```

---

## Tips for Extension Projects

### General Advice:
1. **Start small** - Get one feature working before adding more
2. **Test frequently** - Run your code after every small change
3. **Use print() for debugging** - See what's happening in your code
4. **Read error messages carefully** - They usually tell you what's wrong
5. **Google is your friend** - Search for "python how to [thing you want to do]"

### Project Combinations:
- Start with **Projects 1 & 3** - They're the most useful
- Add **Project 7** to any project to make it look professional
- **Projects 2 & 5** work great together (different personalities for different documents)

### For Supervisors:
These projects progressively teach:
- **Projects 1-3**: File I/O and data structures
- **Projects 4-5**: API features and context management
- **Projects 6-8**: Software engineering practices (monitoring, UX, resource management)

Students can complete 2-3 projects in a day if they're motivated!

---

## You've Got This! 💪

**Stuck on something?** That's completely normal! Every programmer gets stuck. Here's what to do:

1. **Read error messages** - They're trying to help you!
2. **Try the simple version first** - Walk before you run
3. **Google it** - "python how to [your question]" finds amazing answers
4. **Ask your supervisor** - They want to help you succeed
5. **Take a break** - Sometimes your brain needs rest to solve problems

**Most importantly:** Don't give up! The feeling when your code finally works is AMAZING. Every error you fix makes you a better programmer.

---

## 🎯 Challenge Yourself!

Here are some fun goals:

**For Today:**
- Complete at least ONE project
- Make something that makes you go "Whoa, I built that!"
- Break something, then fix it (you'll learn tons)

**For This Week:**
- Combine 2-3 projects into one super-bot
- Show your chatbot to friends/family
- Think of a NEW feature that's not on this list!

**For This Month:**
- Build something completely your own
- Help someone else learn Python
- Start your next big project

---

## 🌟 Final Words

You're not just learning to code - you're learning to **create with AI**. This is the future, and you're building it!

Every line of code you write is practice. Every bug you fix is a lesson. Every feature you add is proof that you can do hard things.

**So go build something incredible!** 🚀

*Remember: Every expert programmer started exactly where you are now. The only difference? They kept going.*

**Now get out there and make something awesome!** 💻✨

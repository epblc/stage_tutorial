# Build Your Own AI Chatbot! 🤖

Welcome! In this tutorial, you'll build your very own command-line chatbot using Azure OpenAI's GPT-5-mini. By the end, you'll have a chatbot that can have conversations and remember what you talked about!

## Getting These Files

If you're reading this on GitHub, here's how to get the tutorial files on your computer:

1. **Click the green "<> Code" button** (top right)
2. **Click "Download ZIP"**
3. **Extract the ZIP file** to your Documents folder
4. **Rename the folder** to `tutorial_python_chatbot` if needed
5. **Open the folder in VS Code** (we'll show you how below!)

If you already have the files on your computer, great! Skip to the next section.

## What You'll Learn

- How to use Python to create interactive programs
- How to connect to Azure's AI services
- How chatbots keep track of conversation history
- The basics of working with APIs (Application Programming Interfaces)

## What You're Building

A smart chatbot that:
- Responds to your messages in natural language
- Remembers the last 20 messages in your conversation
- Runs right in your terminal/command prompt
- Uses GPT-5-mini, a powerful AI model from OpenAI

## Prerequisites

Before you start, you'll need:

1. **Visual Studio Code (VS Code)** - A free code editor
   - Download from [https://code.visualstudio.com/](https://code.visualstudio.com/)
   - See `instructions/VSCODE_SETUP.md` for detailed installation and setup instructions
   - **Why VS Code?** It has a built-in terminal, color coding, and makes coding much easier!

2. **Python 3.13 or newer** installed on your computer
   - **Don't have Python?** See `instructions/PYTHON_INSTALLATION.md` for step-by-step installation instructions
   - Check if you have it: Open VS Code terminal and run `python --version` or `python3 --version`

3. **Azure OpenAI Access**
   - Your supervisor will provide you with:
     - API Key
     - Endpoint URL
     - Deployment Name
   - See `instructions/AZURE_SETUP.md` for details on what information you need

**New to terminals?** Don't worry! Check out `instructions/VSCODE_SETUP.md` - it explains what the terminal is and how to use it in VS Code.

## Step 1: Set Up Your Environment

### Open Your Project in VS Code

1. Open Visual Studio Code
2. Click **File** → **Open Folder...**
3. Navigate to the `tutorial_python_chatbot` folder and open it
4. You should see all the tutorial files in the sidebar on the left

**Need help?** See the "Opening Your Tutorial Project" section in `instructions/VSCODE_SETUP.md`

### Open the Terminal in VS Code

The **terminal** is where you'll run commands and interact with your chatbot.

1. In VS Code, click **Terminal** in the top menu
2. Click **New Terminal**
3. A terminal panel will appear at the bottom of your screen

**Keyboard shortcut:** Press ``Ctrl + ` `` (Windows/Linux) or ``Control + ` `` (Mac)

**What's a terminal?** It's a text-based way to talk to your computer. Instead of clicking buttons, you type commands. See `instructions/VSCODE_SETUP.md` for a full explanation!

### Create a Virtual Environment

A virtual environment keeps your project's packages separate from other Python projects on your computer, preventing conflicts between different versions of packages.

In the VS Code terminal, type:

**Windows:**
```
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You'll see `(venv)` appear at the start of your terminal line - this means the virtual environment is active!

### Install Required Packages

Now let's install the Python packages we need. In the VS Code terminal, type:

**Windows:**
```
pip install -r requirements.txt
```

**Mac/Linux:**
```bash
pip3 install -r requirements.txt
```

This installs:
- `openai` - The Azure OpenAI SDK to talk to the AI
- `python-dotenv` - To keep your API keys safe

### Set Up Your API Credentials

Now we need to create a file to store your Azure credentials safely.

#### Creating the .env File in VS Code

1. In VS Code, look at the file list on the left (the Explorer sidebar)
2. Right-click in the empty space below the files
3. Click **"New File"**
4. Name it **`.env`** (yes, it starts with a dot!)
5. Press Enter

**Alternative method:**
- Click the "New File" icon (📄+) at the top of the Explorer sidebar
- Type `.env` as the filename

#### Adding Your Credentials

Your supervisor will give you three pieces of information. Add them to your `.env` file like this:

```
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=your-deployment-name-here
```

**Example** (with fake values - yours will be different):
```
AZURE_OPENAI_API_KEY=abc123xyz789secretkey456
AZURE_OPENAI_ENDPOINT=https://mycompany-ai.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-5-mini
```

**⚠️ Important Notes:**
- Never share your API key with anyone or upload it to the internet!
- The endpoint should be just the base URL (ending with `/`) - don't include `/openai/responses` or API version
- The deployment name is NOT the same as your resource name - check Azure Portal under "Model deployments"
- Don't forget to **save the file** (`Ctrl + S` or `Cmd + S`)!

## Step 2: Understanding the Code

Let's explore how the chatbot works!

1. In VS Code's file explorer (left sidebar), click on **`chatbot.py`**
2. The file will open in the editor (center area)
3. Read through the code - it has lots of comments to help you understand!

Here's what each part does:

### 1. Imports and Setup
```python
from openai import AzureOpenAI
import os
from dotenv import load_dotenv
```
These lines bring in the tools we need to make our chatbot work.

### 2. Message History
The chatbot keeps track of conversations using a list. It remembers the last 20 messages so the AI knows what you've been talking about!

### 3. The Main Loop
The program runs in a loop, constantly waiting for your input and responding until you type "quit" or "exit".

## Step 3: Run Your Chatbot! 🎉

This is it - the moment you've been working toward! Let's bring your AI chatbot to life!

### Make Sure Your Terminal is Open

If you closed the terminal in VS Code, open it again:
- Click **Terminal** → **New Terminal** in the top menu
- Or press ``Ctrl + ` `` (Windows/Linux) or ``Control + ` `` (Mac)

**Pro tip:** The VS Code terminal automatically opens in your project folder, so you don't need to navigate anywhere!

### Starting the Chatbot

In the terminal at the bottom of VS Code, type one of these commands:

**Windows:**
```
python chatbot.py
```

**Mac/Linux:**
```bash
python3 chatbot.py
```

Then press **Enter**!

> **Note:** If `python` doesn't work on Mac/Linux, use `python3`. If `python3` doesn't work on Windows, use `python`.

### What You Should See

When the chatbot starts successfully, you'll see:
```
============================================================
Welcome to Your AI Chatbot!
============================================================

Chatbot is ready! Type 'quit' or 'exit' to end the conversation.
Type 'clear' to clear the conversation history.

You:
```

**🎊 Congratulations! Your chatbot is alive!** 🎊

Now for the fun part - start chatting! Try these to test it out:

**Simple Questions:**
- "What can you help me with?"
- "Tell me a joke"
- "What's the most interesting thing about AI?"

**Creative Challenges:**
- "Write me a haiku about pizza"
- "Explain quantum physics like I'm 5 years old"
- "Give me 3 ideas for a sci-fi movie plot"

**Test its Memory:**
- Tell it your favorite color, then later ask "What's my favorite color?"
- Have a conversation and see if it remembers what you talked about!

**Get Silly:**
- "If you were a superhero, what would your power be?"
- "Write a rap about being a chatbot"
- "Tell me the most random fact you know"

The AI is smart - it can help with homework, explain concepts, write stories, and much more. Experiment and have fun! 🚀

### Stopping the Chatbot

There are two ways to stop the chatbot:

**Method 1: Graceful Exit (Recommended)**
- Type `quit` or `exit` and press Enter
- The chatbot will say goodbye and close cleanly

**Method 2: Force Stop (Emergency)**
- Press `Ctrl + C` (works on Windows, Mac, and Linux)
- This immediately stops the program
- Use this if the chatbot gets stuck or stops responding

> **Tip:** Always try Method 1 first! Method 2 is for emergencies only.

## How It Works

### The Conversation Loop

1. **You type a message** → Your input is saved
2. **Message gets added to history** → So the AI remembers context
3. **Sent to Azure OpenAI** → The AI processes all recent messages
4. **AI responds** → You see the response
5. **Response added to history** → So the AI remembers what it said
6. **Repeat!**

### Memory Management

The chatbot only keeps the last 20 messages (10 from you, 10 from the AI). Why?
- Keeps conversations focused
- Saves on API costs
- Makes responses faster

The system message (the AI's instructions) is always kept, so the AI always knows how to behave!

## Level Up Your Bot! 💪

Got your chatbot working? Awesome! Now let's make it YOUR own. Pick a challenge that sounds fun:

### 🌟 Beginner Challenges (Start Here!)

**1. Give Your Bot a Personality**
Make it talk like a pirate, scientist, chef, or even a medieval knight! Just change the system message in `chatbot.py`.

**Example Ideas:**
- A friendly robot from the future
- A wise wizard who speaks in riddles
- A sports commentator who's way too excited
- Your favorite movie character

**2. Change the Memory**
Currently remembers 20 messages. Try 10 for shorter memory, or 30 for better context. Edit `MAX_HISTORY` in the code.

**3. Add a Message Counter**
Show how many messages you've sent. Great for tracking your conversation!

### 🌟 Beginner+ Challenges (Bridge to Intermediate)

These challenges are a bit more complex than the beginner ones, but still manageable! They'll teach you important skills that you'll use in the intermediate projects.

**1. Add a Welcome Message with User's Name**

Make your chatbot personal by asking for the user's name when it starts!

**What you'll learn:** Getting user input, storing variables, string formatting

**Where to add it:** In the `main()` function, right after the welcome message (around line 123)

**Hints:**
```python
# After printing the welcome message, add:
user_name = input("What's your name? ").strip()
print(f"Great to meet you, {user_name}! Let's chat!\n")

# Then when displaying AI responses, you could use:
print(f"\nAI (speaking to {user_name}): ", end="", flush=True)
```

**You'll know it worked when:**
- ✓ The chatbot asks for your name when it starts
- ✓ It greets you by name
- ✓ Your name appears in the conversation somewhere

---

**2. Add a Word Counter**

Show how many words the user typed in each message. Great for seeing message complexity!

**What you'll learn:** String manipulation, counting, basic text analysis

**Where to add it:** In the main loop, right after getting user input (around line 141)

**Hints:**
```python
# After getting user_input, add:
word_count = len(user_input.split())
print(f"[You typed {word_count} word{'s' if word_count != 1 else ''}]")
```

**Bonus challenge:** Also count the words in the AI's response!

**You'll know it worked when:**
- ✓ After typing a message, you see "[You typed 5 words]" or similar
- ✓ The count is accurate (try "hello world" = 2 words)
- ✓ Singular/plural works correctly (1 word, not 1 words)

---

**3. Add Response Time Display**

Show how long the AI took to think and respond. This teaches you about timing code execution!

**What you'll learn:** Time tracking, performance measurement, working with the `time` module

**Where to add it:** Around the `get_ai_response()` call in the main loop (around line 145)

**Hints:**
```python
# At the top of your file, add to imports:
import time

# In the main loop, before getting AI response:
start_time = time.time()

print("\nAI: ", end="", flush=True)
response = get_ai_response(user_input)
print(response)

# After getting the response:
end_time = time.time()
elapsed = end_time - start_time
print(f"[Response time: {elapsed:.2f} seconds]")
```

**You'll know it worked when:**
- ✓ After each AI response, you see something like "[Response time: 1.23 seconds]"
- ✓ The time is accurate (should be 1-5 seconds typically)
- ✓ The format shows 2 decimal places (like 2.45, not 2.4567891)

---

**Why these challenges matter:**

These three challenges teach you skills you'll use in the intermediate projects:
- **User input** → You'll need this for saving conversations (entering filename)
- **String processing** → You'll need this for command handling and parsing
- **Time tracking** → You'll need this for conversation analytics and statistics

**Pro Tip:** Try combining challenges! For example, track the total conversation time alongside the message counter, or ask for the user's name and use it in your custom personality!

### 🔥 Intermediate Challenges (Getting Serious!)

**1. Show Conversation History**
Add a command that displays your whole conversation so far.

**2. Save Conversations**
Make your bot save chats to a text file when you quit. Never lose a great conversation again!

**3. Add Timestamps**
Show what time each message was sent. Useful for seeing how long responses take!

### 🚀 Advanced Challenges (For the Brave!)

**1. Load Previous Conversations**
Start where you left off! Load old conversations and continue them.

**2. Built-in Calculator**
Make your bot do math before asking the AI. "What's 25 * 37?" should calculate, then ask AI to explain.

**Pro Tip:** Start with an easy challenge, then work your way up. Each one teaches you something new!

## Want More Challenges? 🚀

Finished the basic chatbot and want to level up? Check out **`MORE_CHALLENGES.md`** for 8 awesome extension projects!

You'll learn how to:
- 💾 Save and load conversations
- 🎭 Give your bot different personalities
- ⚡ Stream responses in real-time (like ChatGPT!)
- 🎨 Add colors and style to make it look professional
- 📊 Track statistics and analyze conversations
- And much more!

**Open `MORE_CHALLENGES.md` to see all the projects with code examples and hints!**

## Troubleshooting

### "Module not found" error
Run `pip install -r requirements.txt` again and make sure it completes successfully.

### "Authentication failed" error
Check your `.env` file:
- Make sure the API key is correct
- Make sure there are no extra spaces
- Confirm with your supervisor that the credentials are active

### "DeploymentNotFound" error (404)
This means your deployment name is incorrect:
- The deployment name is NOT the same as your resource name
- Go to Azure Portal → Your OpenAI Resource → "Model deployments"
- Copy the exact name shown in the "Name" column
- Update `AZURE_OPENAI_DEPLOYMENT_NAME` in your `.env` file

### "Resource not found" error (404)
Check your endpoint URL:
- It should be: `https://your-resource-name.openai.azure.com/`
- Make sure it ends with a `/`
- Do NOT include `/openai/responses` or API version parameters
- The SDK adds these automatically

### The chatbot responds slowly
This is normal! The AI takes a few seconds to think and generate responses, especially for longer messages.

### "Rate limit exceeded" error
You're making requests too quickly. Wait a few seconds between messages.

### "Unsupported parameter" errors
GPT-5-mini has specific requirements:
- Uses `max_completion_tokens` instead of `max_tokens`
- Only supports default temperature (cannot be customized)
- The code in this tutorial is already configured correctly for GPT-5-mini

## 🏆 What You've Accomplished

**You did it!** You've built a real AI chatbot from scratch! Take a moment to appreciate what you've learned:

✅ **API Integration** - You connected to a real AI service used by professionals!
✅ **State Management** - You made a program remember things (conversation history)
✅ **Terminal Skills** - You're comfortable using the command line like a pro
✅ **Environment Variables** - You know how to handle secrets safely
✅ **AI Interaction** - You understand how to "talk" to AI models
✅ **Problem Solving** - You debugged issues and made something work!

**This is just the beginning!** You now have skills that companies pay for. Seriously!

## What's Next? Your AI Journey Continues! 🚀

You've taken your first steps into AI development. Here's where you could go next:

**Make It Visual:**
- Turn your chatbot into a website (learn HTML/CSS/JavaScript)
- Build a mobile app version
- Create a Discord or Slack bot that your friends can use

**Level Up Your AI Skills:**
- Explore image AI (make an AI that can "see" pictures!)
- Try speech recognition (talk to your chatbot with your voice)
- Learn how to train your own AI models

**Build Something Amazing:**
- A homework helper bot for your school
- A game where you chat with AI characters
- A personal assistant that knows your schedule
- An AI dungeon master for D&D campaigns!

**The possibilities are endless.** You just proved you can build real AI applications. What will you create next?

## Questions?

Feel free to ask your supervisor any questions about:
- How the Azure OpenAI service works
- How companies use AI in production
- Career paths in software development and AI
- Anything else you're curious about!

## Resources

- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)

---

Have fun building and experimenting with your chatbot! 🚀

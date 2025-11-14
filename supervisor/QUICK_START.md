# Quick Start Guide for Supervisors

Use this guide to quickly help students get started with the chatbot tutorial.

## Pre-Workshop Checklist

### Azure Setup (Done by Supervisor)
- [ ] Create Azure OpenAI resource
- [ ] Deploy GPT-5-mini model
- [ ] Get API credentials ready:
  - API Key
  - Endpoint (e.g., `https://yourresource.openai.azure.com/`)
  - Deployment Name (NOT resource name!. For instance 'gpt-5-mini')
- [ ] Test credentials with your own setup

### Tutorial Repository Preparation
- [ ] Make sure code is pushed to GitHub repository
- [ ] Test that the ZIP download works
- [ ] Have the repository URL ready to share:
  - Write it on a board/paper for students to see
  - Or create a short URL (bit.ly, tinyurl) for easy typing
  - Example: `https://github.com/your-username/tutorial_python_chatbot`
- [ ] Optional: Share URL via QR code on screen

### Getting the Tutorial Files to Students

**Method: Students Download ZIP from GitHub**

1. **Prepare the repository URL:**
   - Have the GitHub repository URL ready
   - Write it on the board or share via screen: `https://github.com/your-username/tutorial_python_chatbot`
   - Or create a short link (e.g., bit.ly) for easier typing

2. **Guide students through downloading (do this together as a class):**

   **Step 1: Go to the repository**
   - Open a web browser
   - Navigate to the repository URL

   **Step 2: Download the ZIP**
   - Click the green **"<> Code"** button (top right of file list)
   - Click **"Download ZIP"**
   - Browser will download `tutorial_python_chatbot-main.zip`

   **Step 3: Extract the ZIP file**
   - **Windows:**
     - Go to Downloads folder
     - Right-click the ZIP file
     - Click "Extract All..."
     - Choose destination: `C:\Users\[StudentName]\Documents`
     - Click "Extract"
   - **Mac:**
     - Go to Downloads folder
     - Double-click the ZIP file (automatically extracts)
     - Drag the folder to Documents

   **Step 4: Rename the folder (if needed)**
   - The folder might be named `tutorial_python_chatbot-main`
   - Rename it to just `tutorial_python_chatbot`

3. **Verify everyone has the files:**
   - Ask students to open their Documents folder
   - They should see `tutorial_python_chatbot` folder
   - Inside should be files like `START_HERE.md`, `chatbot.py`, etc.

**Alternative: Using Git** (For advanced students or if you want to teach version control)
```bash
git clone https://github.com/your-username/tutorial_python_chatbot.git
cd tutorial_python_chatbot
```

### Student Machine Setup
- [ ] Python 3.13+ installed
- [ ] VS Code installed
- [ ] Tutorial files copied to student's computer
- [ ] Student can navigate to the tutorial folder

## Day 1: Getting Started (2-3 hours)

### Hour 1: Setup & Introduction (30-45 min)

**For Each Student:**

1. **Open VS Code and the Tutorial Folder**
   - Open Visual Studio Code
   - Click **File** → **Open Folder...**
   - Navigate to where they saved `tutorial_python_chatbot`
   - Select the folder and click "Open"
   - **Tip:** You can also drag the folder into VS Code!

2. **Open the Terminal in VS Code**
   - Click **Terminal** → **New Terminal** (or press ``Ctrl + ` ``)
   - The terminal opens at the bottom
   - It should automatically be in the tutorial folder
   - **Explain:** "This is where we type commands to the computer"

3. **Verify Python Installation**
   ```bash
   # Windows
   python --version

   # Mac/Linux
   python3 --version
   ```
   Should show 3.13 or higher.

4. **Create Virtual Environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```
   **Why?** A virtual environment keeps this project's packages isolated, preventing conflicts with other Python projects.

   Students should see `(venv)` at the start of their terminal prompt.

5. **Install Dependencies**
   ```bash
   # Windows
   pip install -r requirements.txt

   # Mac/Linux
   pip3 install -r requirements.txt
   ```

6. **Create .env File in VS Code**

   **Method 1 (VS Code - Recommended):**
   - In VS Code, right-click in the file explorer (left sidebar)
   - Click "New File"
   - Name it `.env`

   **Method 2 (Terminal):**
   - Windows: Right-click in folder → New → Text Document → Name it `.env`
   - Mac/Linux: In terminal: `touch .env`

7. **Add Credentials to .env**
   - Open `.env` file in VS Code
   - Add these three lines (get values from supervisor):
   ```
   AZURE_OPENAI_API_KEY=their-api-key
   AZURE_OPENAI_ENDPOINT=https://yourresource.openai.azure.com/
   AZURE_OPENAI_DEPLOYMENT_NAME=your-deployment-name
   ```
   - **Save the file** (Ctrl+S or Cmd+S)

   **⚠️ Common Mistakes to Watch For:**
   - Endpoint should be JUST the base URL (ends with `/`)
   - Deployment name is NOT the resource name
   - No spaces around `=`
   - No quotes around values
   - File must be saved!

8. **Verify Setup (Recommended)**

   Before running the chatbot, use the setup checker to catch common issues:

   ```bash
   # Windows
   python check_setup.py

   # Mac/Linux
   python3 check_setup.py
   ```

   **What it checks:**
   - ✓ Python version (3.13+ recommended)
   - ✓ Required packages installed (`openai`, `python-dotenv`)
   - ✓ `.env` file exists and has all 3 variables
   - ✓ Endpoint URL format is correct
   - ✓ Detects placeholder values that need to be replaced

   **If all checks pass:**
   ```
   ✅ All checks passed! You're ready to run the chatbot!
      Run: python chatbot.py
   ```

   **If issues found:**
   The script will show exactly what's wrong and how to fix it.

   **Pro Tip:** Have students run this BEFORE asking for help - it catches 90% of setup issues!

9. **First Run**
   ```bash
   # Windows
   python chatbot.py

   # Mac/Linux
   python3 chatbot.py
   ```

### Hour 2: Exploring the Code (45-60 min)

**Guide Students Through:**
1. Open `chatbot.py` in their editor
2. Explain each section:
   - Imports and setup
   - Message history list
   - `add_message_to_history()` function
   - `get_ai_response()` function
   - Main loop

**Key Concepts to Highlight:**
- How the conversation history works (list of dictionaries)
- Why we limit to 20 messages (memory management)
- The system message and its purpose
- How the AI API call works

### Hour 3: Experimentation & Basic Challenges (60 min)

**Have Students Try:**
1. Change the system message to give the bot a personality
2. Adjust the memory limit (try 10 or 30 messages)
3. Modify the welcome message
4. Add a message counter

**Sample Personality System Messages:**
```python
# Pirate
"You are a friendly pirate. Speak like a pirate, use phrases like 'ahoy', 'matey', and 'arr'!"

# Scientist
"You are an enthusiastic scientist who loves explaining things. Use analogies and be excited about science!"

# Poet
"You are a poetic AI who speaks in rhymes and metaphors. Be creative and artistic!"
```

## Day 2: Extensions & Deep Dive (4-5 hours)

### Morning: Choose Your Adventure (2-3 hours)

Students choose 1-2 extension projects based on interest:

**Good Starter Projects:**
- Project 1: Conversation Saver (File I/O)
- Project 3: Smart Command Handler (String processing)
- Project 7: Color and Style (UI/UX)

**For Advanced Students:**
- Project 4: Response Streaming (APIs)
- Project 5: Context Enhancement (Context management)
- Project 6: Analytics (Data analysis)

**Resources:** Point students to `EXTENSION_HINTS.md`

### Afternoon: Polish & Present (2 hours)

**Activities:**
1. Students finish their chosen project
2. Optional: Combine multiple projects
3. Each student demonstrates their chatbot to the group
4. Discussion: What did you learn? What would you add next?

## Common Issues & Solutions

### First: Run the Diagnostic Tool!

Before troubleshooting manually, always run the setup checker:

```bash
python check_setup.py    # Windows
python3 check_setup.py   # Mac/Linux
```

This catches most common issues automatically. If it still doesn't work, check below:

### Installation Issues

**"pip not found"**
- Windows: Add Python to PATH, or use `python -m pip install`
- Mac: Use `pip3` instead

**"Permission denied"**
- Mac/Linux: Use `pip3 install --user -r requirements.txt`

### Runtime Issues

**"Module not found: openai"**
→ Dependencies not installed. Run pip install again.

**"DeploymentNotFound" (404)**
→ Check deployment name - it's NOT the resource name!

**"Resource not found" (404)**
→ Endpoint has extra parts. Should be: `https://name.openai.azure.com/`

**"Unsupported parameter"**
→ Using old code. Make sure they have the updated `chatbot.py` with `max_completion_tokens`

**Chatbot stuck/frozen**
→ Press `Ctrl + C` to force stop

### API Issues

**Slow responses**
→ Normal! Azure AI takes a few seconds to think.

**Rate limit errors**
→ Sending too fast. Wait between messages.

## Time-Saving Tips

### For Supervisors:

1. **Pre-populate .env files** with credentials before students arrive
2. **Have a backup laptop** configured and ready
3. **Test the full setup** on both Windows and Mac beforehand
4. **Print the Quick Start** for easy reference
5. **Have extension project ideas** on a whiteboard
6. **Use `check_setup.py` as first troubleshooting step** - saves tons of debugging time!

### For Fast Learners:

If a student finishes early:
1. Direct them to Extension Projects section in README
2. Suggest combining multiple extensions
3. Challenge: "Can you make the best-looking chatbot?"
4. Pair them with a struggling student as a peer tutor

### For Struggling Students:

1. Focus on getting basic chatbot working first
2. Do the "Easy Challenges" together as a group
3. Pair programming with another student
4. Don't worry about extensions - understanding the basics is success!

## Learning Outcomes

By the end of 2 days, students should understand:

✅ **Programming Concepts:**
- Functions and parameters
- Lists and dictionaries
- Loops and conditionals
- File I/O (if they try extensions)

✅ **Software Engineering:**
- API integration
- Environment variables and security
- State management
- Error handling

✅ **AI Concepts:**
- How chatbots work
- Conversation context/memory
- Prompts and system messages
- Token limits and costs

## Follow-Up Ideas

**After the Workshop:**
- Share a feedback form
- Offer to answer questions via email
- Suggest next learning resources
- Invite them back for advanced workshops!

**For Students Who Want More:**
- Web development (turn this into a web app)
- Discord/Slack bots
- Other Azure AI services
- Machine learning fundamentals

## Emergency Contacts

**Azure Issues:**
- Check service status: https://status.azure.com
- Support: Azure Portal → Help + Support

**Python Issues:**
- Python docs: https://docs.python.org
- Stack Overflow: https://stackoverflow.com

---

## Quick Commands Reference

### Windows
```bash
# Navigate to folder
cd C:\Users\YourName\Documents\tutorial_python_chatbot

# Install dependencies
pip install -r requirements.txt

# Verify setup (before first run)
python check_setup.py

# Run chatbot
python chatbot.py

# Stop chatbot
Ctrl + C (or type "quit")
```

### Mac/Linux
```bash
# Navigate to folder
cd ~/Documents/tutorial_python_chatbot

# Install dependencies
pip3 install -r requirements.txt

# Verify setup (before first run)
python3 check_setup.py

# Run chatbot
python3 chatbot.py

# Stop chatbot
Ctrl + C (or type "quit")
```

---

**Good luck with your workshop! 🚀**

Remember: The goal is to spark interest in programming and AI. Focus on the journey, not perfection!

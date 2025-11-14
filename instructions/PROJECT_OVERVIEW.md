# Project Overview

This document explains what each file in this tutorial does and who should use it.

## Core Files (Students Will Use)

### 📄 `chatbot.py`
**What it is:** The main Python script that runs the chatbot.

**What it does:**
- Connects to Azure OpenAI
- Manages conversation history (remembers last 20 messages)
- Handles user input and AI responses
- Provides commands like "quit", "exit", and "clear"

**Who uses it:** Students will read, modify, and run this file.

### 📄 `.env`
**What it is:** Your secret configuration file with Azure credentials.

**What it does:**
- Stores your API key, endpoint, and deployment name
- Keeps sensitive information separate from code

**Who uses it:** Students create this file and add their credentials to it.

**⚠️ Important:** This file is in `.gitignore` so it won't be uploaded to GitHub!

### 📄 `.env.example`
**What it is:** A template showing what `.env` should look like.

**What it does:**
- Shows the format without revealing real credentials
- Students can copy this and rename it to `.env`

**Who uses it:** Reference for students setting up their environment.

## Documentation Files (For Learning)

### 📘 `START_HERE.md`
**Who it's for:** Students (primary tutorial - START HERE!)

**What's inside:**
- Complete step-by-step tutorial
- How the chatbot works
- Basic challenges (easy, medium, hard)
- Extension project ideas
- Troubleshooting guide

**When to use:** Students read this FIRST to learn how to build the chatbot.

### 📗 `AZURE_SETUP.md`
**Who it's for:** Both supervisors and students

**What's inside:**
- **For supervisors:** How to set up Azure OpenAI and deploy GPT-5-mini
- **For students:** How to get and use Azure credentials
- Security best practices
- Cost information
- Troubleshooting Azure-specific issues

**When to use:** Before starting the tutorial, to get Azure set up correctly.

### 📕 `MORE_CHALLENGES.md`
**Who it's for:** Advanced students (Day 2)

**What's inside:**
- Code examples for 8 extension projects
- Starter code and hints
- Tips for combining projects
- Progressive difficulty

**When to use:** Day 2, when students want to add more features to their chatbot and tackle more advanced challenges.

### 📙 `supervisor/QUICK_START.md`
**Who it's for:** Supervisors only

**What's inside:**
- Workshop schedule (Day 1 & 2)
- Setup checklist
- Common issues and solutions
- Time-saving tips
- Quick command reference

**When to use:** Before and during the workshop to guide students efficiently.

**Location:** In the `supervisor/` folder to keep it organized separately from student materials.

### 📄 `PYTHON_INSTALLATION.md`
**Who it's for:** Students and supervisors

**What's inside:**
- Complete Python 3.13+ installation guide
- Step-by-step for Windows, macOS, and Linux
- Official installer method (recommended)
- Alternative methods (winget, Homebrew)
- Verification steps
- Troubleshooting installation issues

**When to use:** Before the workshop, if Python isn't installed yet.

### 📘 `VSCODE_SETUP.md`
**Who it's for:** Students (especially beginners)

**What's inside:**
- What VS Code is and why we use it
- Installation guide for Windows and macOS
- **What the terminal is** (explained simply!)
- How to open and use the terminal in VS Code
- Basic terminal commands needed for the tutorial
- VS Code features and keyboard shortcuts
- Helpful extensions

**When to use:** At the very beginning, before starting the tutorial. Essential for students who have never used VS Code or the terminal before.

### 📄 `PROJECT_OVERVIEW.md` (this file!)
**Who it's for:** Everyone

**What's inside:**
- Explanation of all project files
- Project structure
- Where to start

**When to use:** First time looking at the project to understand what everything is.

## Configuration Files

### 📄 `requirements.txt`
**What it is:** List of Python packages needed for the project.

**What it does:**
- Tells `pip` what to install
- Ensures everyone has the same versions

**Contains:**
```
openai>=1.12.0          # Azure OpenAI SDK
python-dotenv>=1.0.0    # Load .env files
```

**How to use:**
```bash
pip install -r requirements.txt    # Windows
pip3 install -r requirements.txt   # Mac/Linux
```

### 📄 `.gitignore`
**What it is:** Tells Git which files NOT to upload to GitHub.

**What it does:**
- Protects your `.env` file (with secrets)
- Ignores Python cache files
- Ignores virtual environments

**Who uses it:** Git/GitHub (automatic - students don't need to touch it)

## Folder Structure

```
tutorial_python_chatbot/
│
├── chatbot.py              # Main program (students run this)
├── .env                    # Secrets (students create this)
├── .env.example            # Template for .env
├── requirements.txt        # Python dependencies
├── .gitignore             # Git configuration
│
├── START_HERE.md           # 👈 Main tutorial (STUDENTS START HERE!)
├── MORE_CHALLENGES.md      # Extension projects for Day 2
│
├── instructions/           # 📁 Setup & reference guides
│   ├── VSCODE_SETUP.md     # VS Code & terminal guide
│   ├── PYTHON_INSTALLATION.md  # Python setup guide
│   ├── AZURE_SETUP.md      # Azure configuration guide
│   └── PROJECT_OVERVIEW.md # This file
│
├── supervisor/             # 📁 Supervisor-only materials
│   └── QUICK_START.md      # Workshop guide for supervisors
│
└── (optional folders)
    ├── conversations/      # Saved conversations (if Project 1)
    └── venv/              # Python virtual environment
```

## File Sizes (Approximate)

**Student Files (Root):**
- `chatbot.py`: ~5 KB (150 lines with comments)
- `START_HERE.md`: ~15 KB (comprehensive tutorial, updated for VS Code)
- `MORE_CHALLENGES.md`: ~13 KB (extension project code examples)

**Setup Guides (instructions/):**
- `instructions/VSCODE_SETUP.md`: ~18 KB (VS Code & terminal explanation)
- `instructions/PYTHON_INSTALLATION.md`: ~13 KB (Python installation guide)
- `instructions/AZURE_SETUP.md`: ~7 KB (setup instructions)
- `instructions/PROJECT_OVERVIEW.md`: ~10 KB (this file)

**Supervisor Files (supervisor/):**
- `supervisor/QUICK_START.md`: ~7 KB (workshop guide)

**Total documentation:** ~83 KB

## Getting Started - Which File Do I Need?

### 👨‍🎓 I'm a student just starting:
1. **First time with VS Code?** Read `instructions/VSCODE_SETUP.md` - it explains the terminal!
2. **Don't have Python?** Follow `instructions/PYTHON_INSTALLATION.md`
3. **Read `START_HERE.md`** 👈 This is the main tutorial!
4. Follow the steps to create `.env` with Azure credentials
5. Run `chatbot.py` in VS Code
6. On Day 2, check out `MORE_CHALLENGES.md`

### 👨‍💼 I'm a supervisor preparing:
1. Read `supervisor/QUICK_START.md` first (workshop schedule)
2. Set up Azure using `instructions/AZURE_SETUP.md`
3. Make sure Python 3.13+ and VS Code are installed on all computers
4. Test the setup yourself
5. Be ready to help students with `instructions/VSCODE_SETUP.md` (many have never used a terminal!)
6. Guide them through `START_HERE.md`

### 🔧 I'm having issues:
1. Check the Troubleshooting section in `START_HERE.md`
2. For Azure problems, see `instructions/AZURE_SETUP.md`
3. For workshop issues, see `supervisor/QUICK_START.md`

### 🚀 I'm ready for more:
1. Finish the basic challenges in `START_HERE.md`
2. Pick a project from the Extension section
3. Use `MORE_CHALLENGES.md` for code help
4. Try combining multiple projects!

## Technologies Used

- **Language:** Python 3.13+
- **AI Model:** Azure OpenAI GPT-5-mini
- **Key Libraries:**
  - `openai` - Azure OpenAI Python SDK
  - `python-dotenv` - Environment variable management

## Learning Path

```
Day 1 Morning:
  START_HERE.md → Setup → Run chatbot.py

Day 1 Afternoon:
  START_HERE.md → Understand code → Basic challenges

Day 2 Morning:
  MORE_CHALLENGES.md → Pick project → Build features

Day 2 Afternoon:
  Polish → Present → Discuss learning
```

## File Relationships

```
START_HERE.md ────────┐
                      ├──> Students read tutorials
MORE_CHALLENGES.md ───┘

instructions/AZURE_SETUP.md ──> Setup Azure → Creates credentials → Go into .env

.env.example ───> Template → Students copy → Becomes .env

requirements.txt ──> pip install → Installs packages → chatbot.py uses them

instructions/ ───> Setup guides (VSCODE_SETUP, PYTHON_INSTALLATION, etc.)

supervisor/QUICK_START.md ──> Supervisors reference → Help students with all files
```

## Version History

- **v1.0** - Initial tutorial with GPT-5-mini support
  - Updated for Python 3.13+
  - Uses `max_completion_tokens` parameter
  - Fixed temperature parameter (uses default)
  - Cross-platform instructions (Windows, Mac, Linux)

## Support & Resources

**If something isn't clear:**
1. Check the relevant .md file's Troubleshooting section
2. Ask your supervisor
3. Search error messages online
4. Check Azure OpenAI documentation

**External Resources:**
- [Azure OpenAI Docs](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python Azure SDK](https://learn.microsoft.com/en-us/python/api/overview/azure/openai)

---

**Ready to start?** Go to `START_HERE.md` and begin your chatbot journey! 🚀

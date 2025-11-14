# VS Code Setup Guide for Students

This guide will help you set up Visual Studio Code (VS Code) for the chatbot tutorial. VS Code is a free, powerful code editor that we'll use throughout this workshop.

---

## What is VS Code?

**Visual Studio Code (VS Code)** is a free code editor made by Microsoft. Think of it like Microsoft Word, but specifically designed for writing code instead of essays. It has helpful features like:

- **Color coding** - Different parts of your code appear in different colors
- **Auto-completion** - It suggests code as you type
- **Built-in terminal** - You can run your code without leaving the editor
- **Error detection** - It highlights mistakes before you run your code

---

## Installing VS Code

### Windows

1. Go to [https://code.visualstudio.com/](https://code.visualstudio.com/)
2. Click **"Download for Windows"**
3. Run the downloaded installer
4. Follow the installation wizard:
   - ✅ Check "Add to PATH"
   - ✅ Check "Create desktop icon" (makes it easy to find)
   - ✅ Check "Add 'Open with Code' action to Windows Explorer context menu"
5. Click "Install"
6. Launch VS Code when installation completes

### macOS

1. Go to [https://code.visualstudio.com/](https://code.visualstudio.com/)
2. Click **"Download for Mac"**
3. Open the downloaded `.zip` file
4. Drag **Visual Studio Code** to your **Applications** folder
5. Open VS Code from Applications (or use Spotlight: `Command + Space`, type "VS Code")

### Linux

1. Go to [https://code.visualstudio.com/](https://code.visualstudio.com/)
2. Choose your Linux distribution
3. Follow the specific instructions for your system

---

## Opening Your Tutorial Project

### Method 1: Drag and Drop (Easiest)

1. Open VS Code
2. Drag the `tutorial_python_chatbot` folder from your file explorer/Finder directly into VS Code window
3. VS Code will open the folder and show all files in the sidebar

### Method 2: Open Folder Command

1. Open VS Code
2. Click **File** → **Open Folder...**
3. Navigate to `tutorial_python_chatbot`
4. Click **"Select Folder"** (Windows) or **"Open"** (Mac)

### Method 3: From Command Line

**Windows:**
```cmd
cd C:\Users\YourName\Documents\tutorial_python_chatbot
code .
```

**Mac/Linux:**
```bash
cd ~/Documents/tutorial_python_chatbot
code .
```

The `.` means "current folder".

---

## Understanding the VS Code Interface

When you open your project, you'll see several areas:

```
┌─────────────────────────────────────────────────────────┐
│  File  Edit  View  Terminal  Help         [x] [▢] [-]  │  ← Menu bar
├─────────────────────────────────────────────────────────┤
│ 📁 EXPLORER                           chatbot.py       │
│ ├─📄 chatbot.py                  ┌──────────────────┐  │
│ ├─📄 START_HERE.md                │                  │  │
│ ├─📄 .env                         │   Your code      │  │
│ ├─📄 requirements.txt             │   appears here   │  │
│ └─...                             │                  │  │
│                                   └──────────────────┘  │
│      ↑ Sidebar (File Explorer)          ↑ Editor       │
├─────────────────────────────────────────────────────────┤
│ TERMINAL                                                │
│ $ python chatbot.py              ← Terminal (run code) │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Key Areas:

1. **Sidebar (left)** - Shows all your files
   - Click on a file to open it in the editor

2. **Editor (center/right)** - Where you read and write code
   - Multiple files can be open in tabs at the top

3. **Terminal (bottom)** - Where you run your code
   - This is what we'll use to run `chatbot.py`

---

## What is the Terminal?

### The Simple Explanation

The **terminal** (also called "command line" or "console") is a text-based way to talk to your computer. Instead of clicking icons, you type commands.

**Think of it like this:**
- Normal computer use: You click icons and buttons
- Terminal: You type what you want to do

### Why Do We Use It?

When you run a Python program like our chatbot, you need the terminal to:
1. Tell Python which file to run
2. See the output from your program
3. Type input when the program asks for it
4. Install packages (like the Azure OpenAI SDK)

### Don't Worry!

The terminal might look scary at first (just a black screen with text!), but you'll only need a few simple commands for this tutorial. We'll show you each one.

---

## Opening the Terminal in VS Code

VS Code has a **built-in terminal** so you don't need to open a separate window!

### Method 1: Menu (Easy to Remember)

1. Click **Terminal** in the top menu
2. Click **New Terminal**

### Method 2: Keyboard Shortcut (Faster)

**Windows/Linux:**
- Press **`Ctrl + `** (Control + Backtick)
- The backtick key is usually below the Escape key

**Mac:**
- Press **`Control + `** (Control + Backtick)
- Or **`Cmd + J`** to toggle the terminal panel

### What You'll See

When the terminal opens, you'll see something like this:

**Windows:**
```
PS C:\Users\YourName\Documents\tutorial_python_chatbot>
```

**Mac/Linux:**
```bash
yourname@computer tutorial_python_chatbot %
```

This is called the **"prompt"** - it's where you type commands!

---

## Basic Terminal Commands for This Tutorial

You only need to know a few commands:

### 1. Check Where You Are

Shows your current folder location.

**Command:**
```bash
pwd
```
(stands for "print working directory")

**Windows equivalent:**
```cmd
cd
```

### 2. List Files

See what files are in your current folder.

**Mac/Linux:**
```bash
ls
```

**Windows:**
```cmd
dir
```

You should see `chatbot.py`, `START_HERE.md`, etc.

### 3. Install Python Packages

Install the required packages for your project.

**Windows:**
```cmd
pip install -r requirements.txt
```

**Mac/Linux:**
```bash
pip3 install -r requirements.txt
```

### 4. Run Your Chatbot

Start your chatbot program!

**Windows:**
```cmd
python chatbot.py
```

**Mac/Linux:**
```bash
python3 chatbot.py
```

### 5. Stop a Running Program

If your chatbot is running and you want to stop it:

**All Platforms:**
- Press **`Ctrl + C`**
- This is a "keyboard interrupt" that stops the program immediately

---

## Common Terminal Issues & Solutions

### Issue: "Command not found" or "not recognized"

**Possible causes:**
1. Python isn't installed → Go to `PYTHON_INSTALLATION.md`
2. You're not in the right folder → Check with `pwd` or `cd`
3. Typo in the command → Check your spelling carefully

### Issue: Terminal is in the wrong folder

If your prompt doesn't show `tutorial_python_chatbot`, you need to navigate there:

**Windows:**
```cmd
cd C:\Users\YourName\Documents\tutorial_python_chatbot
```

**Mac/Linux:**
```bash
cd ~/Documents/tutorial_python_chatbot
```

**Pro tip:** In VS Code's integrated terminal, you're usually already in the right folder!

### Issue: Can't type in the terminal

- Make sure you clicked inside the terminal area
- Look for a blinking cursor (that's where text will appear)
- If your program is running, you might need to stop it (`Ctrl + C`) first

### Issue: Text looks weird or has strange characters

- Press `Ctrl + C` to clear any running commands
- Type `clear` (Mac/Linux) or `cls` (Windows) to clear the screen
- Close and reopen the terminal (Terminal → New Terminal)

---

## VS Code Terminal Features

### Multiple Terminals

You can have several terminals open at once!

1. Click the **+** button next to the terminal tabs
2. Each terminal is independent
3. Switch between them by clicking the tabs

**Useful when:**
- Running your chatbot in one terminal
- Installing packages in another

### Terminal Types

VS Code lets you choose different terminal types:

**Windows:**
- Command Prompt (cmd) - Default, simple
- PowerShell - More powerful
- Git Bash - Unix-like commands

**Mac/Linux:**
- bash - Most common
- zsh - Default on newer Macs
- fish - Advanced shell

**For this tutorial:** Use the default! They all work fine.

### Clearing the Terminal

If your terminal gets messy with too much text:

**Mac/Linux:**
```bash
clear
```

**Windows (cmd):**
```cmd
cls
```

**Or:** Just open a new terminal (Terminal → New Terminal)

---

## Helpful VS Code Extensions (Optional)

These extensions make coding even easier:

### 1. Python Extension (Highly Recommended)

**What it does:** Adds Python support to VS Code
- Auto-completion for Python code
- Shows errors as you type
- Runs Python files with one click

**How to install:**
1. Click the **Extensions** icon in the sidebar (looks like 4 squares)
2. Search for "Python"
3. Click the one by Microsoft
4. Click **Install**

### 2. Pylance (Comes with Python Extension)

**What it does:** Makes Python code suggestions even better

### 3. indent-rainbow (Makes Code Pretty)

**What it does:** Colors indentation levels
- Helps you see if your code is aligned correctly
- Useful for Python where indentation matters!

---

## Running Python Code in VS Code

There are three ways to run your chatbot:

### Method 1: In the Terminal (Recommended for This Tutorial)

1. Open terminal in VS Code
2. Type:
   ```bash
   python chatbot.py    # Windows
   python3 chatbot.py   # Mac/Linux
   ```
3. Press Enter

**Why this method:**
- You can interact with the chatbot (type responses)
- You see all the output clearly
- This is how the tutorial is designed

### Method 2: Run Button (Quick Test)

1. Open `chatbot.py` in the editor
2. Look for the **▶️ Run** button in the top-right
3. Click it

**Note:** This also runs in the terminal, just automated!

### Method 3: Right-Click Menu

1. Right-click anywhere in `chatbot.py`
2. Select "Run Python File in Terminal"

---

## Tips for Using VS Code

### Keyboard Shortcuts (Make Life Easier!)

| Action | Windows/Linux | Mac |
|--------|--------------|-----|
| Open file | `Ctrl + P` | `Cmd + P` |
| Save file | `Ctrl + S` | `Cmd + S` |
| Find text | `Ctrl + F` | `Cmd + F` |
| Open terminal | ``Ctrl + ` `` | ``Control + ` `` |
| Comment code | `Ctrl + /` | `Cmd + /` |
| Undo | `Ctrl + Z` | `Cmd + Z` |

### Helpful Features

**1. Auto-Save**
- File → Auto Save
- Your code saves automatically!

**2. Minimap**
- Shows a small version of your whole file on the right
- Click to jump to different parts

**3. IntelliSense (Auto-Complete)**
- Start typing and VS Code suggests completions
- Press `Tab` or `Enter` to accept

**4. Problems Panel**
- Shows errors and warnings
- View → Problems

---

## Quick Start Checklist

Before you start the tutorial, make sure:

- [ ] VS Code is installed
- [ ] You've opened the `tutorial_python_chatbot` folder in VS Code
- [ ] You can see all the files in the sidebar
- [ ] You can open the terminal (Terminal → New Terminal)
- [ ] You're in the right folder (check the terminal prompt)
- [ ] Python is installed (run `python --version` or `python3 --version`)

If all boxes are checked, you're ready to start! 🚀

**Next step:** Open `START_HERE.md` and begin the tutorial!

---

## Troubleshooting VS Code

### VS Code won't open my folder

**Solution:**
- Make sure you're selecting a folder, not a file
- Try dragging the folder directly into VS Code

### Terminal doesn't appear

**Solution:**
- Try `Ctrl + J` to toggle the panel
- View → Terminal → New Terminal
- Restart VS Code

### Colors look weird / hard to read

**Solution:**
- Change the theme: File → Preferences → Color Theme
- Try "Dark+ (default dark)" or "Light+ (default light)"

### Can't see the file explorer sidebar

**Solution:**
- Press `Ctrl + B` (Windows/Linux) or `Cmd + B` (Mac) to toggle it
- Or click View → Explorer

---

## Next Steps

Now that VS Code is set up:

1. ✅ Open the `tutorial_python_chatbot` folder in VS Code
2. ✅ Open the integrated terminal
3. ✅ Continue with the tutorial in `START_HERE.md`

**Remember:** You can always refer back to this guide if you forget how to do something!

---

## For Supervisors: VS Code Setup Tips

**Before the workshop:**
- Have VS Code pre-installed on all computers
- Install the Python extension
- Show students where the terminal is (many have never seen it!)
- Demonstrate opening a folder

**During the workshop:**
- Show how to zoom in/out (Ctrl/Cmd + +/-)
- Teach `Ctrl + S` to save early
- Remind them to look at the terminal for errors

**Common beginner mistakes:**
- Editing the file but not saving it
- Not being in the right folder in the terminal
- Not installing the Python extension

---

**Questions?** Ask your supervisor! They're here to help you get comfortable with VS Code. 👨‍💻

**Ready to code?** Head to `START_HERE.md` and let's build your chatbot! 🤖

# Python Installation Guide

This guide will help you install Python 3.13 or newer on your computer. Follow the instructions for your operating system.

---

## 🪟 Installing Python on Windows

### Method 1: Official Python Installer (Recommended for Beginners)

This is the easiest and most reliable method for most users.

#### Step 1: Download Python

1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Click the big yellow **"Download Python 3.13.x"** button
3. The website automatically detects you're on Windows
4. Save the installer file (it will be named something like `python-3.13.x-amd64.exe`)

#### Step 2: Run the Installer

1. **Double-click** the downloaded installer file
2. **⚠️ IMPORTANT:** Check the box that says **"Add Python to PATH"** at the bottom of the window
   - This is the most common mistake! Don't skip this step!
3. Click **"Install Now"** for the default installation
   - This installs Python to: `C:\Users\[YourName]\AppData\Local\Programs\Python\Python313`

#### Step 3: Verify Installation

1. Open Command Prompt:
   - Press `Windows Key + R`
   - Type `cmd` and press Enter
2. Type this command and press Enter:
   ```
   python --version
   ```
3. You should see something like: `Python 3.13.x`

If you see the version number, congratulations! Python is installed correctly! 🎉

#### Troubleshooting Windows Installation

**Problem:** "python is not recognized as an internal or external command"
- **Solution:** You forgot to check "Add Python to PATH". You need to:
  1. Uninstall Python (Settings → Apps → Python)
  2. Run the installer again
  3. **Check the "Add Python to PATH" box this time!**

**Problem:** I want to customize the installation
- Click **"Customize installation"** instead of "Install Now"
- Useful options:
  - "Install for all users" (requires admin rights)
  - Choose installation location
  - Include pip, documentation, and IDLE

### Method 2: Windows Package Manager (Advanced Users)

If you have Windows 10/11 with winget:

```powershell
winget install Python.Python.3.13
```

Then verify:
```
python --version
```

---

## 🍎 Installing Python on macOS

macOS comes with Python 2.7 pre-installed (very old!), so you need to install Python 3 yourself. There are two main methods:

### Method 1: Official Python Installer (Recommended for Beginners)

This method is simple and works great for this tutorial.

#### Step 1: Install Prerequisites (One-Time Setup)

First, you need to install Xcode Command Line Tools. This is required for Python to work properly.

1. Open **Terminal**:
   - Press `Command + Space`
   - Type `Terminal` and press Enter
2. Run this command:
   ```bash
   xcode-select --install
   ```
3. A popup will appear → Click **"Install"**
4. Wait for it to finish (this may take 5-10 minutes)

#### Step 2: Download Python

1. Go to [https://www.python.org/downloads/macos/](https://www.python.org/downloads/macos/)
2. Click on the latest **"Python 3.13.x"** link
3. Scroll down to the "Files" section
4. Download the **"macOS 64-bit universal2 installer"**
   - This works on both Intel and Apple Silicon (M1/M2/M3/M4) Macs

#### Step 3: Install Python

1. Open the downloaded `.pkg` file
2. Follow the installation wizard:
   - Click "Continue" through the introduction
   - Agree to the license
   - Click "Install" (you may need to enter your password)
3. Wait for installation to complete
4. Click "Close" when finished

#### Step 4: Verify Installation

1. Open **Terminal** (Command + Space, type "Terminal")
2. Type this command:
   ```bash
   python3 --version
   ```
3. You should see: `Python 3.13.x`

If you see the version number, you're all set! 🎉

**Note:** On Mac, you use `python3` (not just `python`) to run Python 3.

### Method 2: Homebrew (Alternative for Mac Users)

Homebrew is a popular package manager for macOS. This method is good if you already use Homebrew or plan to install other development tools.

⚠️ **Note:** Homebrew automatically updates Python, which can sometimes break projects. For this tutorial, the official installer (Method 1) is simpler.

#### Step 1: Install Homebrew (if you don't have it)

1. Open Terminal
2. Run this command:
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
3. Follow the on-screen instructions
4. You may need to add Homebrew to your PATH (the installer will tell you how)

#### Step 2: Install Python with Homebrew

```bash
brew install python@3.13
```

Or for the latest Python 3 version:
```bash
brew install python
```

#### Step 3: Verify Installation

```bash
python3 --version
```

#### Important Note About Homebrew

Starting with Python 3.12, Homebrew requires virtual environments for installing packages. When you run `pip install`, you'll need to:

1. Create a virtual environment:
   ```bash
   python3 -m venv myenv
   ```
2. Activate it:
   ```bash
   source myenv/bin/activate
   ```
3. Then install packages:
   ```bash
   pip install -r requirements.txt
   ```

**For this tutorial:** The official installer (Method 1) avoids this complexity!

---

## 🐧 Installing Python on Linux

Most Linux distributions come with Python 3 pre-installed. Check your version first:

```bash
python3 --version
```

### Ubuntu/Debian

If you need to install or upgrade Python:

```bash
sudo apt update
sudo apt install python3.13
sudo apt install python3-pip
```

### Fedora

```bash
sudo dnf install python3.13
```

### Arch Linux

```bash
sudo pacman -S python
```

---

## Verifying Your Installation

After installing Python on any platform, verify these components:

### 1. Python Version

**Windows:**
```
python --version
```

**Mac/Linux:**
```bash
python3 --version
```

Should show: `Python 3.13.x` or higher

### 2. pip (Package Installer)

**Windows:**
```
pip --version
```

**Mac/Linux:**
```bash
pip3 --version
```

Should show: `pip 24.x` or similar

### 3. Test Python Works

Try running Python interactively:

**Windows:**
```
python
```

**Mac/Linux:**
```bash
python3
```

You should see the Python prompt:
```python
>>>
```

Try a simple command:
```python
>>> print("Hello, Python!")
Hello, Python!
>>> exit()
```

If all of this works, you're ready for the tutorial! 🚀

---

## Common Installation Issues

### Issue: "python not found" or "command not found"

**Windows:**
- You didn't check "Add Python to PATH" during installation
- Reinstall Python and check that box!

**Mac/Linux:**
- Use `python3` instead of `python`
- Make sure you completed the installation

### Issue: Old Python version (2.x)

**Solution:**
- Make sure you downloaded Python 3.13.x, not Python 2.x
- Python 2 is old and no longer supported
- On Mac/Linux, use `python3` specifically

### Issue: Permission denied on Mac/Linux

**Solution:**
```bash
# Don't use sudo with pip!
# Instead, use the --user flag:
pip3 install --user package-name
```

### Issue: Multiple Python versions installed

This is actually okay! You can have multiple versions.

**Windows:** Use `py -3.13` to specify version
**Mac/Linux:** Use `python3.13` to specify version

For this tutorial, any Python 3.13+ works fine.

---

## Next Steps

Now that Python is installed:

1. ✅ **Close and reopen your terminal** (to load the new PATH)
2. ✅ **Navigate to the tutorial folder**
3. ✅ **Install the required packages:**

   **Windows:**
   ```
   pip install -r requirements.txt
   ```

   **Mac/Linux:**
   ```bash
   pip3 install -r requirements.txt
   ```

4. ✅ **Continue with the tutorial in START_HERE.md**

---

## For Supervisors: Pre-Workshop Testing

Before the workshop, test the installation on both Windows and Mac:

**Windows Test:**
```cmd
python --version
pip --version
pip install openai python-dotenv
```

**Mac Test:**
```bash
python3 --version
pip3 --version
pip3 install openai python-dotenv
```

Make sure both complete without errors!

---

## Alternative: Using Python Without Installing (Quick Test Only)

If you just want to try Python quickly without installing:

- **Online:** [https://www.python.org/shell/](https://www.python.org/shell/)
- **Replit:** [https://replit.com/languages/python3](https://replit.com/languages/python3)

⚠️ **Note:** These won't work for this tutorial since you need to install packages and use API keys. You'll need a real installation.

---

## Summary: Quick Reference

| Platform | Installation Method | Command to Check | Command to Run |
|----------|-------------------|------------------|----------------|
| **Windows** | python.org installer | `python --version` | `python chatbot.py` |
| **macOS** | python.org installer | `python3 --version` | `python3 chatbot.py` |
| **macOS** | Homebrew | `python3 --version` | `python3 chatbot.py` |
| **Linux** | System package manager | `python3 --version` | `python3 chatbot.py` |

---

**Questions?** Ask your supervisor for help! They're here to get you set up and coding. 🎓

**Ready to code?** Head to `START_HERE.md` and begin building your chatbot!

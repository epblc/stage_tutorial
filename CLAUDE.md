# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python educational tutorial project designed for high school students (ages 14-15) to learn AI chatbot development. The project teaches students to build a command-line chatbot using Azure OpenAI's GPT-5-mini model over a 2-day workshop.

**Target audience:** First-time Python programmers with no prior coding experience.

## Development Commands

### Setup
```bash
# Create virtual environment (required on modern Python installations)
python -m venv venv                  # Windows
python3 -m venv venv                 # Mac/Linux

# Activate virtual environment
venv\Scripts\activate                # Windows
source venv/bin/activate             # Mac/Linux

# Install dependencies
pip install -r requirements.txt      # Windows
pip3 install -r requirements.txt     # Mac/Linux

# Create environment file
cp .env.example .env
# Then manually add Azure credentials to .env
```

### Running the Chatbot
```bash
python chatbot.py       # Windows
python3 chatbot.py      # Mac/Linux
```

### Testing Credentials
The chatbot requires three environment variables in `.env`:
- `AZURE_OPENAI_API_KEY` - Secret API key
- `AZURE_OPENAI_ENDPOINT` - Base URL (e.g., `https://resource-name.openai.azure.com/`)
- `AZURE_OPENAI_DEPLOYMENT_NAME` - Model deployment name (NOT the resource name)

## Architecture

### Core Application (chatbot.py)
The application is intentionally simple and well-commented for educational purposes:

1. **Message History Management**: Uses a list to store conversation context, maintaining the last 20 messages plus a system message (`MAX_HISTORY = 21`). The system message (index 0) is always preserved when trimming history.

2. **API Integration**: Uses Azure OpenAI SDK with specific GPT-5-mini requirements:
   - API version: `2024-02-15-preview`
   - Uses `max_completion_tokens` parameter (not `max_tokens`)
   - Temperature is not customizable (uses default)

3. **Conversation Loop**: Simple REPL (Read-Eval-Print Loop) with:
   - User input → Add to history → API call → Display response
   - Built-in commands: `quit`, `exit`, `clear`

### Key Design Decisions

**Simplicity over features**: The base chatbot is intentionally minimal to avoid overwhelming beginners. Advanced features are provided as extension projects in `MORE_CHALLENGES.md`.

**Memory management**: 20-message limit teaches resource management while keeping conversations focused. The system message is never trimmed to maintain AI personality.

**Educational comments**: Code contains extensive inline documentation explaining concepts to students who are learning Python.

## File Structure

```
tutorial_python_chatbot/
├── chatbot.py              # Main application (150 lines, heavily commented)
├── requirements.txt        # Only 2 dependencies: openai, python-dotenv
├── .env.example           # Template for credentials
│
├── START_HERE.md          # Primary tutorial (main entry point for students)
├── MORE_CHALLENGES.md     # 8 extension projects with code hints
├── README.md              # GitHub landing page
│
├── instructions/          # Setup guides for students
│   ├── VSCODE_SETUP.md
│   ├── PYTHON_INSTALLATION.md
│   ├── AZURE_SETUP.md
│   └── PROJECT_OVERVIEW.md
│
└── supervisor/            # Workshop facilitation guide
    └── QUICK_START.md
```

## Common Development Tasks

### When Helping Students Debug

**Authentication errors**: Check `.env` file format - no spaces around `=`, no quotes, endpoint ends with `/`

**DeploymentNotFound (404)**: Deployment name is incorrect - it's NOT the same as the resource name

**"Unsupported parameter" errors**: Ensure using `max_completion_tokens` (GPT-5-mini requirement), not `max_tokens`

**Module not found**: Dependencies not installed - run pip install command

### When Adding Features

Keep student skill level in mind:
- Avoid complex abstractions or design patterns
- Add extensive comments explaining WHY, not just WHAT
- Prefer imperative over functional style
- Use clear variable names (e.g., `conversation_history` not `hist`)

### Extension Project Patterns

The 8 extension projects in `MORE_CHALLENGES.md` teach progressively:
1. **File I/O**: Saving/loading conversations (JSON)
2. **Data structures**: Multi-personality system (dictionaries)
3. **String processing**: Command routing and parsing
4. **API features**: Response streaming
5. **Context management**: File loading for RAG-like functionality
6. **Data analysis**: Response time tracking, statistics
7. **UI/UX**: Terminal colors using colorama
8. **Resource management**: Rate limiting, cost estimation

## Azure OpenAI Specifics

**API Version**: Must use `2024-02-15-preview` for GPT-5-mini compatibility

**Endpoint Format**: Must be base URL only (`https://resource.openai.azure.com/`). Do NOT include `/openai/responses` or version parameters - the SDK adds these.

**Parameters**: GPT-5-mini has restrictions:
- Use `max_completion_tokens` instead of `max_tokens`
- Cannot customize temperature
- Stream mode supported with `stream=True`

## Important Constraints

1. **Never commit `.env`**: Contains sensitive API keys - already in .gitignore
2. **Maintain Python 3.13+ compatibility**: Tutorial specifies this version
3. **Keep educational tone**: When modifying docs or code, remember the audience is 14-15 year olds
4. **Preserve VS Code workflow**: Tutorial teaches students to use VS Code terminal - avoid suggesting alternative IDEs
5. **Cross-platform support**: All commands must work on Windows, Mac, and Linux

## Workshop Context

This is designed as a 2-day workshop:
- **Day 1** (2-3 hours): Setup, run basic chatbot, understand code, simple personality changes
- **Day 2** (4-5 hours): Choose 1-2 extension projects, implement, demo to group

Supervisors handle Azure setup and provide credentials to students. Students focus on Python and AI concepts, not cloud infrastructure.

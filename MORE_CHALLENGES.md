# 🚀 MEER UITDAGINGEN: Level Up Je Chatbot!

Klaar om je basis chatbot om te vormen tot iets GEWELDIGS? Deze gids heeft **8 toffe projecten** met code voorbeelden en hints!

## Hoe Gebruik Je Deze Gids

1. **Kies een project** dat leuk klinkt
2. **Probeer het eerst zelf** - worstelen is hoe je leert!
3. **Gebruik de hints** als je vast zit
4. **Experimenteer en breek dingen** - zo ontdek je nieuwe ideeën!
5. **Combineer projecten** voor een epische eindcreatie

**Onthoud:** Er is geen "juiste" manier om deze te doen. Als je code werkt, heb je het gehaald! 🎉

---

## Project 1: Conversation Saver 💾

### Hint 1: Opslaan naar JSON
Python's `json` module maakt het opslaan van data makkelijk:

```python
import json
from datetime import datetime

def save_conversation(filename):
    """Sla de gespreksgeschiedenis op in een JSON bestand"""
    # Maak een data structuur met metadata
    save_data = {
        "timestamp": datetime.now().isoformat(),
        "messages": conversation_history,
        "message_count": len(conversation_history)
    }

    # Schrijf naar bestand
    with open(f"conversations/{filename}.json", "w") as f:
        json.dump(save_data, f, indent=2)

    print(f"✓ Gesprek opgeslagen naar {filename}.json")
```

### Hint 2: Laden vanuit JSON
```python
def load_conversation(filename):
    """Laad een gespreksgeschiedenis uit een JSON bestand"""
    global conversation_history

    try:
        with open(f"conversations/{filename}.json", "r") as f:
            save_data = json.load(f)

        conversation_history = save_data["messages"]
        print(f"✓ Gesprek geladen van {save_data['timestamp']}")
        print(f"  ({save_data['message_count']} berichten)")
    except FileNotFoundError:
        print(f"❌ Geen gesprek gevonden met naam: {filename}")
```

### Hint 3: Opgeslagen Gesprekken Tonen
```python
import os

def list_conversations():
    """Toon alle opgeslagen gesprekken"""
    if not os.path.exists("conversations"):
        print("Nog geen opgeslagen gesprekken!")
        return

    files = [f for f in os.listdir("conversations") if f.endswith(".json")]

    if not files:
        print("Nog geen opgeslagen gesprekken!")
        return

    print("\n📚 Opgeslagen Gesprekken:")
    for filename in files:
        print(f"  - {filename[:-5]}")  # Verwijder .json extensie
```

**Vergeet niet:** Maak eerst een `conversations` directory aan!

---

## Project 2: Multi-Personality Bot 🎭

### Hint 1: Definieer Persoonlijkheden
```python
PERSONALITIES = {
    "default": {
        "name": "Vriendelijke Assistent",
        "system_message": "Je bent een behulpzame, vriendelijke AI assistent..."
    },
    "piraat": {
        "name": "Kapitein Chatbot",
        "system_message": "Je bent een vriendelijke piraat. Praat als een piraat, gebruik zinnen als 'ahoy', 'maat', en 'arr'. Wees behulpzaam maar blijf in karakter!"
    },
    "leraar": {
        "name": "Professor Bot",
        "system_message": "Je bent een geduldige, bemoedigende leraar. Leg concepten duidelijk uit, gebruik voorbeelden, en moedig altijd leren aan."
    },
    "dichter": {
        "name": "De Bard",
        "system_message": "Je bent een poëtische AI die graag spreekt in rijm en metaforen. Wees creatief en artistiek in je antwoorden."
    }
}
```

### Hint 2: Persoonlijkheden Wisselen
```python
current_personality = "default"

def switch_personality(personality_key):
    """Wissel naar een andere persoonlijkheid"""
    global current_personality, conversation_history

    if personality_key not in PERSONALITIES:
        print(f"❌ Onbekende persoonlijkheid. Probeer: {', '.join(PERSONALITIES.keys())}")
        return

    current_personality = personality_key
    personality = PERSONALITIES[personality_key]

    # Reset gesprek met nieuwe system message
    conversation_history = [{
        "role": "system",
        "content": personality["system_message"]
    }]

    print(f"✓ Gewisseld naar: {personality['name']}")
```

### Hint 3: Update Je Main Loop
```python
# In je main() functie
if user_input.startswith('/persoonlijkheid '):
    personality_name = user_input.split(' ', 1)[1]
    switch_personality(personality_name)
    continue
```

---

## Project 3: Smart Command Handler 🤖

### Hint 1: Command Router
```python
def handle_command(command):
    """Routeer commands naar de juiste handler"""
    parts = command.split()
    cmd = parts[0].lower()

    if cmd == '/help':
        show_help()
    elif cmd == '/stats':
        show_stats()
    elif cmd == '/geschiedenis':
        num = int(parts[1]) if len(parts) > 1 else 10
        show_history(num)
    elif cmd == '/export':
        filename = parts[1] if len(parts) > 1 else "conversation"
        export_conversation(filename)
    else:
        print(f"❌ Onbekend command: {cmd}")
        print("   Typ /help om beschikbare commands te zien")
```

### Hint 2: Statistieken Functie
```python
def show_stats():
    """Toon gespreksstatistieken"""
    # Tel de system message niet mee
    messages = conversation_history[1:]

    user_messages = [m for m in messages if m["role"] == "user"]
    ai_messages = [m for m in messages if m["role"] == "assistant"]

    total_words = sum(len(m["content"].split()) for m in messages)
    avg_user_length = sum(len(m["content"].split()) for m in user_messages) / max(len(user_messages), 1)
    avg_ai_length = sum(len(m["content"].split()) for m in ai_messages) / max(len(ai_messages), 1)

    print("\n📊 Gespreksstatistieken")
    print("=" * 40)
    print(f"Totaal berichten: {len(messages)}")
    print(f"Jouw berichten: {len(user_messages)}")
    print(f"AI berichten: {len(ai_messages)}")
    print(f"Totaal woorden: {total_words}")
    print(f"Gem. gebruiker berichtlengte: {avg_user_length:.1f} woorden")
    print(f"Gem. AI berichtlengte: {avg_ai_length:.1f} woorden")
    print("=" * 40 + "\n")
```

---

## Project 4: Response Streaming ⚡

### Hint: Streaming Responses
```python
def get_ai_response_streaming(user_message):
    """Krijg AI antwoord met streaming (toont tekst terwijl het binnenkomt)"""
    add_message_to_history("user", user_message)

    try:
        print("\nAI: ", end="", flush=True)

        # Maak streaming request
        stream = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=conversation_history,
            max_completion_tokens=10000,
            stream=True  # Zet streaming aan!
        )

        full_response = ""

        # Verwerk elk chunk terwijl het binnenkomt
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                content = chunk.choices[0].delta.content
                print(content, end="", flush=True)
                full_response += content

        print()  # Nieuwe regel na antwoord

        # Voeg compleet antwoord toe aan history
        add_message_to_history("assistant", full_response)

    except Exception as e:
        print(f"\nSorry, er is een fout opgetreden: {str(e)}")
```

---

## Project 5: Context Enhancement 📚

### Hint: Bestand Context Laden
```python
def load_file_context(filename):
    """Laad de inhoud van een bestand in de gesprekscontext"""
    try:
        with open(filename, 'r') as f:
            content = f.read()

        # Voeg bestandsinhoud toe als een user message
        context_message = f"Ik geef je de inhoud van een bestand. Lees het en wees klaar om vragen erover te beantwoorden:\n\n{content}"
        add_message_to_history("user", context_message)

        # Krijg bevestiging van AI
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=conversation_history,
            max_completion_tokens=100
        )

        ai_message = response.choices[0].message.content
        add_message_to_history("assistant", ai_message)

        print(f"✓ {filename} geladen in context")
        print(f"AI: {ai_message}\n")

    except FileNotFoundError:
        print(f"❌ Bestand niet gevonden: {filename}")
```

---

## Project 6: Conversation Analytics 📊

### Hint: Response Times Bijhouden
```python
import time

# Voeg bovenaan je bestand toe
response_times = []

def get_ai_response(user_message):
    """Aangepast om response tijd bij te houden"""
    add_message_to_history("user", user_message)

    start_time = time.time()

    try:
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=conversation_history,
            max_completion_tokens=10000
        )

        end_time = time.time()
        response_time = end_time - start_time
        response_times.append(response_time)

        ai_message = response.choices[0].message.content
        add_message_to_history("assistant", ai_message)

        return ai_message

    except Exception as e:
        return f"Sorry, er is een fout opgetreden: {str(e)}"

def show_analytics():
    """Toon analytics over response tijden"""
    if not response_times:
        print("Nog geen response data!")
        return

    avg_time = sum(response_times) / len(response_times)
    min_time = min(response_times)
    max_time = max(response_times)

    print(f"\n⚡ Response Tijd Analytics")
    print(f"Gemiddeld: {avg_time:.2f}s")
    print(f"Snelste: {min_time:.2f}s")
    print(f"Traagste: {max_time:.2f}s\n")
```

---

## Project 7: Kleur en Stijl 🎨

### Hint: Colorama Gebruiken
Voeg eerst toe aan requirements.txt:
```
colorama>=0.4.6
```

Dan in je code:
```python
from colorama import init, Fore, Back, Style

# Initialiseer colorama
init()

# In je main loop, in plaats van plain print:
def print_user_message(message):
    print(f"{Fore.GREEN}Jij: {Style.RESET_ALL}{message}")

def print_ai_message(message):
    print(f"{Fore.CYAN}AI: {Style.RESET_ALL}{message}")

def print_command_result(message):
    print(f"{Fore.YELLOW}{message}{Style.RESET_ALL}")

def print_error(message):
    print(f"{Fore.RED}❌ {message}{Style.RESET_ALL}")

# Voorbeeld gebruik:
print_ai_message("Hallo! Hoe kan ik je helpen?")
print_error("Dat command bestaat niet!")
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

## Project 8: Rate Limiting & Veiligheid ⚠️

### Hint: API Calls Bijhouden
```python
import time
from collections import deque

# Houd recente API calls bij (timestamp, geschatte tokens)
api_calls = deque()
MAX_CALLS_PER_MINUTE = 10
COST_PER_1K_TOKENS = 0.0001  # Bij benadering, check Azure pricing

def estimate_tokens(text):
    """Ruwe schatting: 1 token ≈ 4 karakters"""
    return len(text) // 4

def check_rate_limit():
    """Check of we binnen rate limits zijn"""
    now = time.time()
    one_minute_ago = now - 60

    # Verwijder oude calls
    while api_calls and api_calls[0][0] < one_minute_ago:
        api_calls.popleft()

    if len(api_calls) >= MAX_CALLS_PER_MINUTE:
        wait_time = 60 - (now - api_calls[0][0])
        print(f"⚠️  Rate limit bereikt! Wacht {wait_time:.0f} seconden...")
        return False

    return True

def estimate_cost():
    """Schat totale kosten tot nu toe"""
    total_tokens = sum(tokens for _, tokens in api_calls)
    cost = (total_tokens / 1000) * COST_PER_1K_TOKENS
    return cost, total_tokens

# In je get_ai_response functie:
def get_ai_response(user_message):
    if not check_rate_limit():
        return "Wacht even voordat je nog een bericht stuurt."

    # ... rest van je code ...

    # Na succesvolle call:
    estimated_tokens = estimate_tokens(user_message + ai_message)
    api_calls.append((time.time(), estimated_tokens))
```

---

## Tips voor Extensie Projecten

### Algemeen Advies:
1. **Begin klein** - Krijg één feature werkend voordat je meer toevoegt
2. **Test vaak** - Draai je code na elke kleine verandering
3. **Gebruik print() voor debugging** - Zie wat er gebeurt in je code
4. **Lees foutmeldingen zorgvuldig** - Ze vertellen je meestal wat er mis is
5. **Google is je vriend** - Zoek naar "python hoe doe je [ding dat je wil doen]"

### Project Combinaties:
- Begin met **Projecten 1 & 3** - Ze zijn het meest nuttig
- Voeg **Project 7** toe aan elk project om het er professioneel uit te laten zien
- **Projecten 2 & 5** werken geweldig samen (verschillende persoonlijkheden voor verschillende documenten)

### Voor Begeleiders:
Deze projecten leren progressief:
- **Projecten 1-3**: File I/O en data structuren
- **Projecten 4-5**: API features en context management
- **Projecten 6-8**: Software engineering practices (monitoring, UX, resource management)

Studenten kunnen 2-3 projecten op een dag voltooien als ze gemotiveerd zijn!

---

## Je Kunt Dit! 💪

**Vastgelopen?** Dat is compleet normaal! Elke programmeur loopt vast. Dit is wat je moet doen:

1. **Lees foutmeldingen** - Ze proberen je te helpen!
2. **Probeer eerst de simpele versie** - Kruip voordat je loopt
3. **Google het** - "python hoe doe je [jouw vraag]" vindt geweldige antwoorden
4. **Vraag je begeleider** - Ze willen dat je slaagt
5. **Neem een pauze** - Soms heeft je brein rust nodig om problemen op te lossen

**Het belangrijkste:** Geef niet op! Het gevoel wanneer je code eindelijk werkt is GEWELDIG. Elke fout die je fixt maakt je een betere programmeur.

---

## 🎯 Daag Jezelf Uit!

Hier zijn wat leuke doelen:

**Voor Vandaag:**
- Voltooi tenminste ÉÉN project
- Maak iets waar je denkt "Wow, dit heb ik gebouwd!"
- Breek iets, repareer het dan (je leert er tonnen van)

**Voor Deze Week:**
- Combineer 2-3 projecten in één super-bot
- Laat je chatbot zien aan vrienden/familie
- Bedenk een NIEUWE feature die niet op deze lijst staat!

**Voor Deze Maand:**
- Bouw iets compleet van jezelf
- Help iemand anders Python leren
- Start je volgende grote project

---

## 🌟 Laatste Woorden

Je leert niet alleen programmeren - je leert **creëren met AI**. Dit is de toekomst, en jij bouwt eraan!

Elke regel code die je schrijft is oefening. Elke bug die je fixt is een les. Elke feature die je toevoegt is bewijs dat je moeilijke dingen kunt doen.

**Dus ga iets ongelooflijks bouwen!** 🚀

*Onthoud: Elke expert programmeur begon precies waar jij nu bent. Het enige verschil? Ze bleven doorgaan.*

**Ga nu naar buiten en maak iets geweldigs!** 💻✨

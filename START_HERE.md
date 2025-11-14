# Bouw Je Eigen AI Chatbot! 🤖

Welkom! In deze tutorial ga je je eigen command-line chatbot bouwen met Azure OpenAI's GPT-5-mini. Aan het einde heb je een chatbot die gesprekken kan voeren en onthoudt waarover je hebt gepraat!

## Hoe krijg je hulp?

Je begeleider helpt je met de eerste stappen om de chatbot te laten werken op je laptop. Als je vragen hebt mag je die altijd stellen! Alles mag je vragen, je begeleider wil je graag helpen en dingen uitleggen.

Daarna kun je zelf aan de slag en dingen uitproberen. Je begeleider is altijd in de buurt en kan je helpen!

## Wat Je Gaat Leren

- Hoe je Python gebruikt om interactieve programma's te maken
- Hoe je verbinding maakt met de chatbot
- Hoe chatbots gesprekken onthouden

## Wat Je Gaat Bouwen

Een slimme chatbot die:
- Reageert op je berichten
- De laatste 20 berichten in je gesprek onthoudt
- Direct in je terminal/command draait
- GPT-5-mini gebruikt, een krachtig AI model van OpenAI

## Vereisten

Voordat je begint, heb je nodig (je begeleider helpt je hier bij):

1. **Visual Studio Code (VS Code)** - Een gratis code editor
   - Download van [https://code.visualstudio.com/](https://code.visualstudio.com/)
   - Zie `instructions/VSCODE_SETUP.md` voor gedetailleerde installatie instructies
   - **Waarom VS Code?** Het heeft een ingebouwde terminal, kleurcodering, en maakt programmeren veel makkelijker!

2. **Python 3.13 of nieuwer** geïnstalleerd op je computer
   - **Heb je Python niet?** Zie `instructions/PYTHON_INSTALLATION.md` voor stap-voor-stap installatie instructies
   - Controleer of je het hebt: Open VS Code terminal en voer `python --version` of `python3 --version` uit

3. **Azure OpenAI Toegang**
   - Je begeleider geeft je:
     - API Key
     - Endpoint URL
     - Deployment Name

**Nieuw met terminals?** Geen zorgen! Je begeleider legt het uit.

## Stap 1: Stel Je Omgeving In

### Open Je Project in VS Code

1. Open Visual Studio Code
2. Klik **File** → **Open Folder...**
3. Navigeer naar de `tutorial_python_chatbot` map en open deze
4. Je ziet alle bestanden in de sidebar links moeten zien

### Open de Terminal in VS Code

De **terminal** is waar je commands uitvoert en met je chatbot communiceert.

1. In VS Code, klik **Terminal** in het top menu
2. Klik **New Terminal**
3. Een terminal paneel verschijnt onderaan je scherm

**Sneltoets:** Druk ``Ctrl + ` `` (Windows/Linux) of ``Control + ` `` (Mac)

**Wat is een terminal?** Het is een tekstgebaseerde manier om met je computer te praten. In plaats van op knoppen te klikken, typ je commands. Zie `instructions/VSCODE_SETUP.md` voor een volledige uitleg!

### Maak een Virtual Environment

Een virtual environment is best een lastig ding, maar wel nodig. 

In de VS Code terminal, typ:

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

Je ziet `(venv)` verschijnen aan het begin van je terminal regel - dit betekent dat de virtual environment actief is!

### Installeer Vereiste Packages

Laten we nu de Python packages installeren die we nodig hebben. In de VS Code terminal, typ:

**Windows:**
```
pip install -r requirements.txt
```

**Mac/Linux:**
```bash
pip3 install -r requirements.txt
```

Dit installeert:
- `openai` - De Azure OpenAI SDK om met de AI te praten
- `python-dotenv` - Om je API keys veilig te houden

### Stel Je API Credentials In

Nu moeten we een bestand maken om je Azure credentials veilig op te slaan.

#### Het .env Bestand Aanmaken in VS Code

1. In VS Code, kijk naar de bestandenlijst links (de Explorer sidebar)
2. Klik rechts in de lege ruimte onder de bestanden
3. Klik **"New File"**
4. Noem het **`.env`** (ja, het begint met een punt!)
5. Druk Enter

**Alternatieve methode:**
- Klik op het "New File" icoon (📄+) bovenaan de Explorer sidebar
- Typ `.env` als bestandsnaam

#### Je Credentials Toevoegen

Je begeleider geeft je drie stukjes informatie. Voeg ze toe aan je `.env` bestand zoals dit:

```
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=your-deployment-name-here
```

**Voorbeeld** (met nep waarden - de jouwe zullen anders zijn):
```
AZURE_OPENAI_API_KEY=abc123xyz789secretkey456
AZURE_OPENAI_ENDPOINT=https://mycompany-ai.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-5-mini
```

Vergeet niet het bestand op te slaan.

Zo, dat was het installeren, nu kunnen we aan de slag!

## Stap 2: Start Je Chatbot! 🎉

Dit is het - het moment waar je naartoe hebt gewerkt! Laten we je AI chatbot tot leven brengen!

### Zorg Dat Je Terminal Open Is

Als je de terminal in VS Code hebt gesloten, open hem opnieuw:
- Klik **Terminal** → **New Terminal** in het top menu
- Of druk ``Ctrl + ` `` (Windows/Linux) of ``Control + ` `` (Mac)

**Pro tip:** De VS Code terminal opent automatisch in je project map, dus je hoeft nergens naartoe te navigeren!

### De Chatbot Starten

In de terminal onderaan VS Code, typ één van deze commands:

**Windows:**
```
python chatbot.py
```

**Mac/Linux:**
```bash
python3 chatbot.py
```

Druk dan op **Enter**!

> **Note:** Als `python` niet werkt op Mac/Linux, gebruik `python3`. Als `python3` niet werkt op Windows, gebruik `python`.

### Wat Je Zou Moeten Zien

Wanneer de chatbot succesvol start, zie je:
```
============================================================
Welkom bij Je AI Chatbot!
============================================================

Chatbot is klaar! Typ 'quit' of 'exit' om het gesprek te beëindigen.
Typ 'clear' om de gespreksgeschiedenis te wissen.

Jij:
```

**🎊 Gefeliciteerd! Je chatbot leeft!** 🎊

Nu het leuke deel - begin met chatten! Probeer deze om het te testen:

**Simpele Vragen:**
- "Waarmee kun je me helpen?"
- "Vertel me een grap"
- "Wat is het interessantste aan AI?"

**Creatieve Uitdagingen:**
- "Schrijf een haiku over pizza"
- "Leg kwantumfysica uit alsof ik 5 jaar oud ben"
- "Geef me 3 ideeën voor een sci-fi film plot"

**Test Het Geheugen:**
- Vertel je favoriete kleur, vraag later "Wat is mijn favoriete kleur?"
- Voer een gesprek en kijk of het onthoudt waarover je hebt gepraat!

**Wordt Gek:**
- "Als je een superheld was, wat zou je kracht zijn?"
- "Schrijf een rap over een chatbot zijn"
- "Vertel me het meest random feit dat je weet"

De AI is slim - het kan helpen met huiswerk, concepten uitleggen, verhalen schrijven, en veel meer. Experimenteer en heb plezier! 🚀

### De Chatbot Stoppen

Er zijn twee manieren om de chatbot te stoppen:

**Methode 1: Graceful Exit (Aanbevolen)**
- Typ `quit` of `exit` en druk Enter
- De chatbot zegt gedag en sluit netjes af

**Methode 2: Force Stop (Noodgeval)**
- Druk `Ctrl + C` (werkt op Windows, Mac, en Linux)
- Dit stopt het programma onmiddellijk
- Gebruik dit als de chatbot vastloopt of stopt met reageren

> **Tip:** Probeer altijd Methode 1 eerst! Methode 2 is alleen voor noodgevallen.

## Stap 3: De Code Begrijpen

Leuk hè! Nu je de chatbot hebt gezien werken, laten we onderzoeken hoe het werkt!

1. In VS Code's file explorer (linker sidebar), klik op **`chatbot.py`**
2. Het bestand opent in de editor (midden gebied)
3. Lees de code door - het heeft veel commentaar om je te helpen begrijpen!

### De Conversation Loop

1. **Je typt een bericht** → Je input wordt opgeslagen
2. **Bericht wordt toegevoegd aan history** → Zodat de AI context onthoudt
3. **Verzonden naar Azure OpenAI** → De AI verwerkt alle recente berichten
4. **AI reageert** → Je ziet het antwoord
5. **Antwoord toegevoegd aan history** → Zodat de AI onthoudt wat het zei
6. **Herhalen!**

### Memory Management

De chatbot houdt alleen de laatste 20 berichten bij (10 van jou, 10 van de AI). Waarom?
- Houdt gesprekken gefocust
- Bespaart op API kosten
- Maakt antwoorden sneller

De system message (de instructies van de AI) wordt altijd bewaard, zodat de AI altijd weet hoe te gedragen!

## Level Up Je Bot! 💪

Werkt je chatbot? Geweldig! Laten we hem VAN JOU maken. Kies een uitdaging die leuk klinkt:

### 🌟 Beginner Uitdagingen (Begin Hier!)

**1. Geef Je Bot een Persoonlijkheid**
Laat hem praten als een piraat, wetenschapper, kok, of zelfs een middeleeuwse ridder! Verander gewoon de system message in `chatbot.py`.

**Voorbeeld Ideeën:**
- Een vriendelijke robot uit de toekomst
- Een wijze tovenaar die in raadsels spreekt
- Een sportcommentator die veel te enthousiast is
- Je favoriete film personage

**2. Verander Het Geheugen**
Onthoudt momenteel 20 berichten. Probeer 10 voor korter geheugen, of 30 voor betere context. Wijzig `MAX_HISTORY` in de code.

**3. Voeg een Bericht Teller Toe**
Laat zien hoeveel berichten je hebt gestuurd. Geweldig voor het bijhouden van je gesprek!

### 🌟 Beginner+ Uitdagingen

Deze uitdagingen zijn iets complexer dan de beginner uitdagingen, maar nog steeds haalbaar! Ze leren je belangrijke vaardigheden die je gebruikt in de intermediate projecten.

**1. Voeg een Welkomstbericht met Gebruikersnaam Toe**

Maak je chatbot persoonlijk door te vragen naar de naam van de gebruiker wanneer het start!

**Wat je leert:** User input krijgen, variabelen opslaan, string formatting

**Waar toe te voegen:** In de `main()` functie, direct na het welkomstbericht (rond regel 123)

**Hints:**
```python
# Na het printen van het welkomstbericht, voeg toe:
user_name = input("Wat is je naam? ").strip()
print(f"Leuk je te ontmoeten, {user_name}! Laten we chatten!\n")

# Dan bij het tonen van AI antwoorden, kun je gebruiken:
print(f"\nAI (spreekt met {user_name}): ", end="", flush=True)
```

**Je weet dat het werkt wanneer:**
- ✓ De chatbot vraagt naar je naam wanneer het start
- ✓ Het begroet je bij naam
- ✓ Je naam verschijnt ergens in het gesprek

---

**2. Voeg een Woorden Teller Toe**

Laat zien hoeveel woorden de gebruiker in elk bericht typte. Geweldig om bericht complexiteit te zien!

**Wat je leert:** String manipulatie, tellen, basis text analyse

**Waar toe te voegen:** In de main loop, direct na het krijgen van user input (rond regel 141)

**Hints:**
```python
# Na het krijgen van user_input, voeg toe:
word_count = len(user_input.split())
print(f"[Je typte {word_count} woord{'en' if word_count != 1 else ''}]")
```

**Bonus uitdaging:** Tel ook de woorden in het AI antwoord!

**Je weet dat het werkt wanneer:**
- ✓ Na het typen van een bericht, zie je "[Je typte 5 woorden]" of vergelijkbaar
- ✓ De telling is accuraat (probeer "hallo wereld" = 2 woorden)
- ✓ Enkelvoud/meervoud werkt correct (1 woord, niet 1 woorden)

---

**3. Voeg Response Time Display Toe**

Laat zien hoe lang de AI erover deed om te denken en te reageren. Dit leert je over timing code execution!

**Wat je leert:** Time tracking, performance measurement, werken met de `time` module

**Waar toe te voegen:** Rond de `get_ai_response()` call in de main loop (rond regel 145)

**Hints:**
```python
# Bovenaan je bestand, voeg toe aan imports:
import time

# In de main loop, voordat je AI response krijgt:
start_time = time.time()

print("\nAI: ", end="", flush=True)
response = get_ai_response(user_input)
print(response)

# Na het krijgen van het response:
end_time = time.time()
elapsed = end_time - start_time
print(f"[Response tijd: {elapsed:.2f} seconden]")
```

**Je weet dat het werkt wanneer:**
- ✓ Na elk AI antwoord, zie je zoiets als "[Response tijd: 1.23 seconden]"
- ✓ De tijd is accuraat (zou normaal 1-5 seconden moeten zijn)
- ✓ Het formaat toont 2 decimalen (zoals 2.45, niet 2.4567891)

---

**Waarom deze uitdagingen belangrijk zijn:**

Deze drie uitdagingen leren je vaardigheden die je gebruikt in de intermediate projecten:
- **User input** → Je hebt dit nodig voor het opslaan van gesprekken (bestandsnaam invoeren)
- **String processing** → Je hebt dit nodig voor command handling en parsing
- **Time tracking** → Je hebt dit nodig voor conversation analytics en statistieken

**Pro Tip:** Probeer uitdagingen te combineren! Bijvoorbeeld, track de totale gesprekstijd naast de bericht teller, of vraag naar de naam van de gebruiker en gebruik het in je custom persoonlijkheid!

### 🔥 Intermediate Uitdagingen (Nu Wordt Het Serieus!)

**1. Toon Conversation History**
Voeg een command toe dat je hele gesprek tot nu toe toont.

**2. Sla Gesprekken Op**
Laat je bot chats opslaan in een text bestand wanneer je stopt. Verlies nooit meer een geweldig gesprek!

**3. Voeg Timestamps Toe**
Laat zien wanneer elk bericht was verzonden. Handig om te zien hoe lang antwoorden duren!

### 🚀 Advanced Uitdagingen (Voor De Dapperen!)

**1. Laad Vorige Gesprekken**
Begin waar je was gebleven! Laad oude gesprekken en ga ermee door.

**2. Ingebouwde Calculator**
Laat je bot wiskunde doen voordat je de AI vraagt. "Wat is 25 * 37?" zou moeten berekenen, dan AI vragen om uit te leggen.

**Pro Tip:** Begin met een makkelijke uitdaging, werk je dan omhoog. Elk leert je iets nieuws!

## Wil Je Meer Uitdagingen? 🚀

Klaar met de basis chatbot en wil je level up? Bekijk **`MORE_CHALLENGES.md`** voor 8 geweldige extensie projecten!

Je leert hoe je:
- 💾 Gesprekken opslaat en laadt
- 🎭 Je bot verschillende persoonlijkheden geeft
- ⚡ Responses in real-time streamt (zoals ChatGPT!)
- 🎨 Kleuren en stijl toevoegt om het professioneel te laten lijken
- 📊 Statistieken bijhoudt en gesprekken analyseert
- En veel meer!

**Open `MORE_CHALLENGES.md` om alle projecten te zien met code voorbeelden en hints!**

## Troubleshooting

### "Module not found" error
Voer `pip install -r requirements.txt` opnieuw uit en zorg dat het succesvol compleet is.

### "Authentication failed" error
Check je `.env` bestand:
- Zorg dat de API key correct is
- Zorg dat er geen extra spaties zijn
- Bevestig met je begeleider dat de credentials actief zijn

### "DeploymentNotFound" error (404)
Dit betekent dat je deployment name incorrect is:
- De deployment name is NIET hetzelfde als je resource name
- Ga naar Azure Portal → Je OpenAI Resource → "Model deployments"
- Kopieer de exacte naam getoond in de "Name" kolom
- Update `AZURE_OPENAI_DEPLOYMENT_NAME` in je `.env` bestand

### "Resource not found" error (404)
Check je endpoint URL:
- Het zou moeten zijn: `https://your-resource-name.openai.azure.com/`
- Zorg dat het eindigt met een `/`
- Voeg GEEN `/openai/responses` of API version parameters toe
- De SDK voegt deze automatisch toe

### De chatbot reageert langzaam
Dit is normaal! De AI neemt een paar seconden om te denken en antwoorden te genereren, vooral voor langere berichten.

### "Rate limit exceeded" error
Je stuurt te snel verzoeken. Wacht een paar seconden tussen berichten.

### "Unsupported parameter" errors
GPT-5-mini heeft specifieke vereisten:
- Gebruikt `max_completion_tokens` in plaats van `max_tokens`
- Ondersteunt alleen default temperature (kan niet aangepast worden)
- De code in deze tutorial is al correct geconfigureerd voor GPT-5-mini

## 🏆 Wat Je Hebt Bereikt

**Je hebt het gedaan!** Je hebt een echte AI chatbot vanaf nul gebouwd! Neem even de tijd om te waarderen wat je hebt geleerd:

✅ **API Integration** - Je hebt verbinding gemaakt met een echte AI service die professionals gebruiken!
✅ **State Management** - Je hebt een programma dingen laten onthouden (conversation history)
✅ **Terminal Skills** - Je bent comfortabel met het gebruik van de command line als een pro
✅ **Environment Variables** - Je weet hoe je veilig met secrets omgaat
✅ **AI Interaction** - Je begrijpt hoe je met AI modellen "praat"
✅ **Problem Solving** - Je hebt problemen gedebugd en iets laten werken!

**Dit is nog maar het begin!** Je hebt nu vaardigheden waar bedrijven voor betalen. Echt waar!

## Wat Nu? Je AI Reis Gaat Verder! 🚀

Je hebt je eerste stappen in AI development gezet. Hier kun je nu naartoe:

**Maak Het Visueel:**
- Zet je chatbot om in een website (leer HTML/CSS/JavaScript)
- Bouw een mobile app versie
- Creëer een Discord of Slack bot die je vrienden kunnen gebruiken

**Level Up Je AI Vaardigheden:**
- Ontdek image AI (maak een AI die "kan zien" in foto's!)
- Probeer speech recognition (praat met je chatbot met je stem)
- Leer hoe je je eigen AI modellen traint

**Bouw Iets Geweldigs:**
- Een huiswerk hulp bot voor school
- Een spel waar je chat met AI personages
- Een persoonlijke assistent die je agenda kent
- Een AI dungeon master voor D&D campaigns!

**De mogelijkheden zijn eindeloos.** Je hebt net bewezen dat je echte AI applicaties kunt bouwen. Wat ga je nu maken?

## Vragen?

Vraag gerust je begeleider over:
- Hoe de Azure OpenAI service werkt
- Hoe bedrijven AI gebruiken
- Carrière in software development en AI
- Alles anders waar je nieuwsgierig naar bent!

## Resources

- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)

---

Veel plezier met bouwen en experimenteren met je chatbot! 🚀

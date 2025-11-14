"""
Simpele Command-Line Chatbot met Azure OpenAI
==============================================
Deze chatbot gebruikt Azure's GPT-5-mini model om gesprekken met je te voeren.
Het onthoudt de laatste 20 berichten om context in het gesprek te behouden.

Gemaakt voor middelbare scholieren die leren over AI en programmeren!
"""

# Importeer de benodigde libraries
from openai import AzureOpenAI  # Azure's OpenAI SDK
import os  # Voor toegang tot environment variabelen
from dotenv import load_dotenv  # Voor het laden van .env bestand

# Laad environment variabelen uit .env bestand
# Dit houdt onze API keys veilig en gescheiden van onze code
load_dotenv()

# Initialiseer de Azure OpenAI client
# Dit maakt een verbinding met Azure's AI services
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),  # Je geheime API key
    api_version="2024-02-15-preview",  # De versie van de API die we gebruiken
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")  # De URL naar Azure's service
)

# Haal de deployment name op (dit is het specifieke AI model dat we gebruiken)
DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

# Dit is het maximum aantal berichten om te onthouden
# We houden 20 berichten bij (10 van jou, 10 van de AI) plus de system message
MAX_HISTORY = 21  # 1 system message + 20 conversatie berichten

# Initialiseer de gespreksgeschiedenis
# Deze list zal alle berichten in ons gesprek opslaan
conversation_history = [
    {
        "role": "system",
        "content": "Je bent een behulpzame, vriendelijke AI assistent. Je praat met een middelbare scholier die leert over AI en programmeren. Wees bemoedigend, duidelijk, en maak uitleg gemakkelijk te begrijpen."
    }
]


def add_message_to_history(role, content):
    """
    Voegt een nieuw bericht toe aan de gespreksgeschiedenis.

    Parameters:
    - role: "user" (voor jouw berichten) of "assistant" (voor AI antwoorden)
    - content: De daadwerkelijke tekst van het bericht
    """
    # Maak een bericht dictionary
    message = {"role": role, "content": content}

    # Voeg het bericht toe aan onze history
    conversation_history.append(message)

    # Houd alleen de laatste MAX_HISTORY berichten bij
    # We houden altijd het eerste bericht (system message), dan de meest recente
    if len(conversation_history) > MAX_HISTORY:
        # Houd de system message (index 0) en de meest recente berichten
        conversation_history[:] = [conversation_history[0]] + conversation_history[-(MAX_HISTORY-1):]


def get_ai_response(user_message):
    """
    Stuurt je bericht naar de AI en krijgt een antwoord.

    Parameters:
    - user_message: Wat je typte

    Returns:
    - Het antwoord van de AI als string
    """
    # Voeg je bericht toe aan de history
    add_message_to_history("user", user_message)

    try:
        # Stuur de hele gespreksgeschiedenis naar Azure OpenAI
        # Dit stelt de AI in staat om de context van je gesprek te begrijpen
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,  # Welk AI model te gebruiken
            messages=conversation_history,  # Alle berichten tot nu toe
            max_completion_tokens=10000  # Maximale lengte van het antwoord
        )

        # Haal het antwoord van de AI uit de API response
        ai_message = response.choices[0].message.content

        # Check of antwoord werd afgekapt door token limiet
        if response.choices[0].finish_reason == "length":
            ai_message += "\n\n[Opmerking: Het antwoord werd afgekapt. Vraag om een kortere uitleg of verhoog max_completion_tokens in de code]"

        # Voeg het antwoord van de AI toe aan de history
        add_message_to_history("assistant", ai_message)

        # Geef het antwoord terug
        return ai_message

    except Exception as e:
        # Als er iets misgaat, geef een foutmelding terug
        return f"Sorry, er is een fout opgetreden: {str(e)}"


def clear_history():
    """
    Wist de gespreksgeschiedenis (behalve de system message).
    Dit geeft je een frisse start terwijl de AI's persoonlijkheid behouden blijft.
    """
    global conversation_history
    # Houd alleen de system message (de eerste)
    conversation_history = [conversation_history[0]]
    print("\n✓ Gespreksgeschiedenis gewist!\n")


def main():
    """
    De main functie die de chatbot draait.
    Dit creëert een loop die blijft vragen om je input.
    """
    print("=" * 60)
    print("Welkom bij Je AI Chatbot!")
    print("=" * 60)
    print("\nChatbot is klaar! Typ 'quit' of 'exit' om het gesprek te beëindigen.")
    print("Typ 'clear' om de gespreksgeschiedenis te wissen.")
    print()

    # Hoofd conversatie loop
    while True:
        # Krijg input van de gebruiker
        user_input = input("Jij: ").strip()

        # Check of de gebruiker wil stoppen
        if user_input.lower() in ['quit', 'exit']:
            print("\nBedankt voor het chatten! Tot ziens! 👋\n")
            break

        # Check of de gebruiker de history wil wissen
        if user_input.lower() == 'clear':
            clear_history()
            continue

        # Sla lege berichten over
        if not user_input:
            continue

        # Krijg het antwoord van de AI
        print("\nAI: ", end="", flush=True)
        response = get_ai_response(user_input)
        print(response)
        print()  # Lege regel voor betere leesbaarheid


# Dit is het startpunt van het programma
# Wanneer je "python chatbot.py" uitvoert, wordt dit uitgevoerd
if __name__ == "__main__":
    main()

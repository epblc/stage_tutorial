"""
Environment Setup Checker
=========================
Voer dit script uit om te verifiëren dat je omgeving correct is ingesteld
voordat je de chatbot draait.

Gebruik: python check_setup.py
"""

import sys
import os

def check_python_version():
    """Controleer of Python versie 3.13 of nieuwer is"""
    version = sys.version_info
    print(f"✓ Python versie: {version.major}.{version.minor}.{version.micro}")

    if version.major < 3 or (version.major == 3 and version.minor < 13):
        print("  ⚠️  Waarschuwing: Python 3.13+ aanbevolen, maar werkt mogelijk met 3.8+")
        return False
    return True

def check_packages():
    """Controleer of vereiste packages zijn geïnstalleerd"""
    try:
        import openai
        print(f"✓ openai package geïnstalleerd (versie {openai.__version__})")
    except ImportError:
        print("✗ openai package NIET geïnstalleerd")
        print("  Oplossing: pip install -r requirements.txt")
        return False

    try:
        import dotenv
        print("✓ python-dotenv package geïnstalleerd")
    except ImportError:
        print("✗ python-dotenv package NIET geïnstalleerd")
        print("  Oplossing: pip install -r requirements.txt")
        return False

    return True

def check_env_file():
    """Controleer of .env bestand bestaat en vereiste variabelen heeft"""
    if not os.path.exists(".env"):
        print("✗ .env bestand NIET gevonden")
        print("  Oplossing: Maak .env bestand en voeg je Azure credentials toe")
        return False

    print("✓ .env bestand bestaat")

    from dotenv import load_dotenv
    load_dotenv()

    required_vars = [
        "AZURE_OPENAI_API_KEY",
        "AZURE_OPENAI_ENDPOINT",
        "AZURE_OPENAI_DEPLOYMENT_NAME"
    ]

    all_present = True
    for var in required_vars:
        value = os.getenv(var)
        if not value:
            print(f"  ✗ {var} ontbreekt of is leeg")
            all_present = False
        elif value.startswith("your-") or value == "test-key-12345":
            print(f"  ⚠️  {var} lijkt een placeholder te zijn - vervang met echte waarde")
            all_present = False
        else:
            # Show partial value for verification
            if "KEY" in var:
                display = value[:8] + "..." + value[-4:] if len(value) > 12 else "***"
            else:
                display = value[:30] + "..." if len(value) > 30 else value
            print(f"  ✓ {var} = {display}")

    return all_present

def check_endpoint_format():
    """Controleer of endpoint URL correct is geformatteerd"""
    from dotenv import load_dotenv
    load_dotenv()

    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "")

    if not endpoint:
        return False

    if not endpoint.startswith("https://"):
        print("  ⚠️  Endpoint moet beginnen met https://")
        return False

    if not endpoint.endswith("/"):
        print("  ⚠️  Endpoint moet eindigen met /")
        return False

    if "/openai/deployments" in endpoint:
        print("  ⚠️  Endpoint moet alleen basis URL zijn, niet /openai/deployments bevatten")
        return False

    print("✓ Endpoint formaat ziet er correct uit")
    return True

def main():
    print("=" * 60)
    print("Chatbot Environment Setup Checker")
    print("=" * 60)
    print()

    checks = [
        ("Python Versie", check_python_version),
        ("Vereiste Packages", check_packages),
        ("Environment Bestand", check_env_file),
        ("Endpoint Formaat", check_endpoint_format),
    ]

    results = []
    for name, check_func in checks:
        print(f"\n[{name}]")
        try:
            result = check_func()
            results.append(result)
        except Exception as e:
            print(f"✗ Fout bij controleren {name}: {e}")
            results.append(False)

    print("\n" + "=" * 60)
    if all(results):
        print("✅ Alle checks geslaagd! Je bent klaar om de chatbot te draaien!")
        print("   Voer uit: python chatbot.py")
    else:
        print("⚠️  Enkele problemen gevonden. Los ze op en voer dit script opnieuw uit.")
    print("=" * 60)

if __name__ == "__main__":
    main()

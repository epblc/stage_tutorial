"""
Environment Setup Checker
=========================
Run this script to verify your environment is set up correctly
before running the chatbot.

Usage: python check_setup.py
"""

import sys
import os

def check_python_version():
    """Check if Python version is 3.13 or newer"""
    version = sys.version_info
    print(f"✓ Python version: {version.major}.{version.minor}.{version.micro}")

    if version.major < 3 or (version.major == 3 and version.minor < 13):
        print("  ⚠️  Warning: Python 3.13+ recommended, but might work with 3.8+")
        return False
    return True

def check_packages():
    """Check if required packages are installed"""
    try:
        import openai
        print(f"✓ openai package installed (version {openai.__version__})")
    except ImportError:
        print("✗ openai package NOT installed")
        print("  Fix: pip install -r requirements.txt")
        return False

    try:
        import dotenv
        print("✓ python-dotenv package installed")
    except ImportError:
        print("✗ python-dotenv package NOT installed")
        print("  Fix: pip install -r requirements.txt")
        return False

    return True

def check_env_file():
    """Check if .env file exists and has required variables"""
    if not os.path.exists(".env"):
        print("✗ .env file NOT found")
        print("  Fix: Create .env file and add your Azure credentials")
        return False

    print("✓ .env file exists")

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
            print(f"  ✗ {var} is missing or empty")
            all_present = False
        elif value.startswith("your-") or value == "test-key-12345":
            print(f"  ⚠️  {var} appears to be a placeholder - replace with real value")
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
    """Check if endpoint URL is correctly formatted"""
    from dotenv import load_dotenv
    load_dotenv()

    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "")

    if not endpoint:
        return False

    if not endpoint.startswith("https://"):
        print("  ⚠️  Endpoint should start with https://")
        return False

    if not endpoint.endswith("/"):
        print("  ⚠️  Endpoint should end with /")
        return False

    if "/openai/deployments" in endpoint:
        print("  ⚠️  Endpoint should be base URL only, not include /openai/deployments")
        return False

    print("✓ Endpoint format looks correct")
    return True

def main():
    print("=" * 60)
    print("Chatbot Environment Setup Checker")
    print("=" * 60)
    print()

    checks = [
        ("Python Version", check_python_version),
        ("Required Packages", check_packages),
        ("Environment File", check_env_file),
        ("Endpoint Format", check_endpoint_format),
    ]

    results = []
    for name, check_func in checks:
        print(f"\n[{name}]")
        try:
            result = check_func()
            results.append(result)
        except Exception as e:
            print(f"✗ Error checking {name}: {e}")
            results.append(False)

    print("\n" + "=" * 60)
    if all(results):
        print("✅ All checks passed! You're ready to run the chatbot!")
        print("   Run: python chatbot.py")
    else:
        print("⚠️  Some issues found. Fix them and run this script again.")
    print("=" * 60)

if __name__ == "__main__":
    main()

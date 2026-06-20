import os
import sys
import subprocess
from pathlib import Path


# ==========================================
# UI HELPERS
# ==========================================

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def header():
    clear()

    print("╔══════════════════════════════════════════════════════════╗")
    print("║           🐍 PYTHON ENVIRONMENT SETUP TOOL              ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()


def ask_yes_no(message):
    while True:

        answer = input(f"{message} (y/n): ").strip().lower()

        if answer in ["y", "yes"]:
            return True

        if answer in ["n", "no"]:
            return False

        print("Please enter y or n")


# ==========================================
# MAIN
# ==========================================

header()

root = Path.cwd()
requirements_file = root / "requirements.txt"

print(f"📁 Current Directory : {root}")
print()

# ------------------------------------------
# REQUIREMENTS FILE CHECK
# ------------------------------------------

if requirements_file.exists():

    print("✅ requirements.txt found")
    print()

    proceed = ask_yes_no(
        "Do you want to create .venv and install dependencies?"
    )

    if not proceed:
        print("\n❌ Operation cancelled")
        sys.exit()

else:

    print("⚠ requirements.txt not found")
    print()

    create_file = ask_yes_no(
        "Do you want to create requirements.txt?"
    )

    if not create_file:

        print("\n❌ Exiting...")
        sys.exit()

    requirements_file.touch()

    print()
    print("✅ requirements.txt created")
    print(f"📄 Location: {requirements_file}")
    print()
    print("Add your libraries to requirements.txt and run again.")
    print()

    sys.exit()


# ------------------------------------------
# CREATE VENV
# ------------------------------------------

print()
print("🚀 Creating virtual environment...")
print()

subprocess.run(
    [sys.executable, "-m", "venv", ".venv"],
    check=True
)

print("✅ .venv created")


# ------------------------------------------
# PIP PATH
# ------------------------------------------

if os.name == "nt":
    pip_path = ".venv\\Scripts\\pip.exe"
else:
    pip_path = ".venv/bin/pip"


# ------------------------------------------
# UPGRADE PIP
# ------------------------------------------

print()
print("⬆ Upgrading pip...")
print()

subprocess.run(
    [pip_path, "install", "--upgrade", "pip"],
    check=True
)

print("✅ pip upgraded")


# ------------------------------------------
# INSTALL REQUIREMENTS
# ------------------------------------------

print()
print("📦 Installing dependencies...")
print()

subprocess.run(
    [pip_path, "install", "-r", "requirements.txt"],
    check=True
)

print()
print("✅ All dependencies installed successfully")


# ------------------------------------------
# ACTIVATION COMMANDS
# ------------------------------------------

print()
print("════════════════════════════════════════════")
print("🎉 SETUP COMPLETE")
print("════════════════════════════════════════════")
print()

print("Activate virtual environment:")

if os.name == "nt":
    print()
    print("PowerShell:")
    print(".venv\\Scripts\\Activate.ps1")
    print()
    print("CMD:")
    print(".venv\\Scripts\\activate.bat")
else:
    print()
    print("source .venv/bin/activate")

print()
print("Happy Coding 🚀")
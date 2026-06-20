from pathlib import Path
import os

# ==================================================
# PROJECT SETUP
# ==================================================

project_name = input("📦 Enter Project Name: ").strip()

if not project_name:
    project_name = "MyProject"

root = Path(project_name)
root.mkdir(exist_ok=True)

current = root


# ==================================================
# HELPERS
# ==================================================

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def breadcrumb(path):
    return " > ".join(path.parts)


def print_tree(path, prefix=""):
    items = sorted(
        path.iterdir(),
        key=lambda x: (x.is_file(), x.name.lower())
    )

    for index, item in enumerate(items):
        is_last = index == len(items) - 1

        connector = "└── " if is_last else "├── "

        if item.is_dir():
            print(prefix + connector + f"📁 {item.name}")

            extension = "    " if is_last else "│   "
            print_tree(item, prefix + extension)

        else:
            print(prefix + connector + f"📄 {item.name}")


def get_folders():
    return sorted(
        [x for x in current.iterdir() if x.is_dir()],
        key=lambda x: x.name.lower()
    )


# ==================================================
# UI
# ==================================================

def render():
    clear()

    width = 65

    print("╔" + "═" * width + "╗")
    print("║" + "🚀 PROJECT BUILDER".center(width) + "║")
    print("╚" + "═" * width + "╝")

    print()
    print(f"📦 Project : {root.name}")
    print(f"📍 Current : {breadcrumb(current)}")

    print("\n" + "─" * 67)

    print("\n🌳 PROJECT STRUCTURE\n")

    print(f"📁 {root.name}")
    print_tree(root)

    print("\n" + "─" * 67)

    folders = get_folders()

    print("\n📂 AVAILABLE FOLDERS\n")

    if folders:
        for i, folder in enumerate(folders, start=1):
            print(f"[{i}] 📁 {folder.name}")
    else:
        print("No folders available.")

    print("\n" + "─" * 67)

    print("\n🛠 ACTIONS\n")

    print("[1] 📁 Create Folder")
    print("[2] 📄 Create File")
    print("[3] 📂 Open Folder")
    print("[4] ⬅ Go Back")
    print("[5] ⚡ Quick Create")
    print("[6] ❌ Finish")

    print("\n" + "─" * 67)


# ==================================================
# QUICK CREATE
# ==================================================

def quick_create():
    print("\n⚡ QUICK CREATE")
    print("Enter paths one by one.")
    print("Examples:")
    print("backend/index.js")
    print("backend/config/ApiConfig.ts")
    print("mobile/src/screens/LoginScreen.tsx")
    print("\nType DONE when finished.\n")

    while True:

        item = input("➜ ")

        if item.upper() == "DONE":
            break

        item = item.strip()

        if not item:
            continue

        full_path = root / item

        # file
        if "." in full_path.name:

            full_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            full_path.touch(exist_ok=True)

        # folder
        else:
            full_path.mkdir(
                parents=True,
                exist_ok=True
            )

    print("\n✅ Quick creation completed.")
    input("\nPress Enter to continue...")


# ==================================================
# MAIN LOOP
# ==================================================

while True:

    render()

    choice = input("\n➜ Select Option: ").strip()

    # CREATE FOLDER
    if choice == "1":

        folder_name = input("\n📁 Folder Name: ").strip()

        if folder_name:
            (current / folder_name).mkdir(
                parents=True,
                exist_ok=True
            )

            print(f"\n✅ Folder '{folder_name}' created.")

        input("\nPress Enter to continue...")

    # CREATE FILE
    elif choice == "2":

        file_name = input("\n📄 File Name: ").strip()

        if file_name:

            file_path = current / file_name

            file_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            file_path.touch(exist_ok=True)

            print(f"\n✅ File '{file_name}' created.")

        input("\nPress Enter to continue...")

    # OPEN FOLDER
    elif choice == "3":

        folders = get_folders()

        if not folders:
            print("\n❌ No folders available.")
            input("\nPress Enter to continue...")
            continue

        try:

            selected = int(
                input("\n📂 Folder Number: ")
            )

            if 1 <= selected <= len(folders):
                current = folders[selected - 1]
            else:
                print("\n❌ Invalid selection.")
                input("\nPress Enter to continue...")

        except:
            print("\n❌ Invalid input.")
            input("\nPress Enter to continue...")

    # BACK
    elif choice == "4":

        if current != root:
            current = current.parent
        else:
            print("\n⚠ Already at root.")
            input("\nPress Enter to continue...")

    # QUICK CREATE
    elif choice == "5":
        quick_create()

    # FINISH
    elif choice == "6":

        clear()

        print("\n🎉 PROJECT CREATED SUCCESSFULLY\n")

        print(f"📦 Name     : {root.name}")
        print(f"📁 Location : {root.resolve()}")

        print("\n🌳 FINAL STRUCTURE\n")

        print(f"📁 {root.name}")
        print_tree(root)

        print("\n✅ Done!\n")

        break

    else:

        print("\n❌ Invalid option.")
        input("\nPress Enter to continue...")
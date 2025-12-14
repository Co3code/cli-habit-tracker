import json
import os
from datetime import date

DATA_FILE = "habits.json"


def load_habits():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_habits(habits):
    with open(DATA_FILE, "w") as file:
        json.dump(habits, file, indent=2)


def add_habit(habits):
    name = input("Enter habit name: ").strip()
    if not name:
        print("Habit name cannot be empty.")
        return

    if name in habits:
        print("Habit already exists.")
        return

    habits[name] = {"completed_dates": []}
    save_habits(habits)
    print(f"Habit '{name}' added successfully.")


def complete_habit(habits):
    name = input("Enter habit name to mark complete: ").strip()

    if name not in habits:
        print("Habit not found.")
        return

    today = date.today().isoformat()

    if today in habits[name]["completed_dates"]:
        print("This habit is already completed today.")
        return

    habits[name]["completed_dates"].append(today)
    save_habits(habits)
    print(f"Habit '{name}' marked as completed for today.")


def view_progress(habits):
    if not habits:
        print("No habits found. Add one first!")
        return

    print("\nHabit Progress:")
    for habit, data in habits.items():
        total = len(data["completed_dates"])
        print(f"- {habit}: completed {total} time(s)")


def main():
    habits = load_habits()

    while True:
        print("\n=== Habit Tracker ===")
        print("1. Add Habit")
        print("2. Mark Habit as Completed Today")
        print("3. View Progress")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_habit(habits)
        elif choice == "2":
            complete_habit(habits)
        elif choice == "3":
            view_progress(habits)
        elif choice == "4":
            print("Goodbye! Keep building good habits 💪")
            break
        else:
            print("Invalid choice. Please select 1–4.")


if __name__ == "__main__":
    main()

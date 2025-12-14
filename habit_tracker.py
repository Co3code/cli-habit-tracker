import json
import os
from datetime import date, timedelta

DATA_FILE = "habits.json"

# -------------------- File Operations --------------------
def load_habits():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_habits(habits):
    with open(DATA_FILE, "w") as file:
        json.dump(habits, file, indent=2)

# -------------------- Habit Operations --------------------
def add_habit(habits):
    name = input("Enter new habit name: ").strip().lower()
    if not name:
        print("Habit name cannot be empty.")
        return
    if name in habits:
        print("Habit already exists.")
        return
    habits[name] = {"completed_dates": []}
    save_habits(habits)
    print(f"Habit '{name}' added successfully.")

def delete_habit(habits):
    if not habits:
        print("No habits to delete.")
        return
    print("Your habits:", ", ".join(habits.keys()))
    name = input("Enter habit name to delete: ").strip().lower()
    if name not in habits:
        print("Habit not found.")
        return
    confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").strip().lower()
    if confirm == 'y':
        habits.pop(name)
        save_habits(habits)
        print(f"Habit '{name}' deleted.")
    else:
        print("Deletion canceled.")

def complete_habit(habits):
    if not habits:
        print("No habits to complete. Add one first!")
        return
    print("Your habits:", ", ".join(habits.keys()))
    name = input("Enter habit name to mark complete: ").strip().lower()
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

    today = date.today()
    print("\n=== Habit Progress ===")
    for habit, data in habits.items():
        completed_dates = [date.fromisoformat(d) for d in data["completed_dates"]]
        total = len(completed_dates)

        # Calculate current streak
        streak = 0
        check_date = today
        while check_date in completed_dates:
            streak += 1
            check_date -= timedelta(days=1)

        print(f"- {habit}: completed {total} time(s), current streak: {streak} day(s)")
        if completed_dates:
            print("  Completed dates:", ", ".join(d.isoformat() for d in completed_dates))

# -------------------- Main Program --------------------
def main():
    habits = load_habits()

    while True:
        print("\n=== Habit Tracker ===")
        print("1. Add Habit")
        print("2. Mark Habit as Completed Today")
        print("3. View Progress")
        print("4. Delete Habit")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_habit(habits)
        elif choice == "2":
            complete_habit(habits)
        elif choice == "3":
            view_progress(habits)
        elif choice == "4":
            delete_habit(habits)
        elif choice == "5":
            print("Goodbye! Keep building good habits 💪")
            break
        else:
            print("Invalid choice. Please select 1–5.")

if __name__ == "__main__":
    main()

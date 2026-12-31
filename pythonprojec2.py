#basic project 2
import json
from pathlib import Path

DATA_FILE = Path("todos.json")


def load_tasks() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_tasks(tasks: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def show_tasks(tasks: list[dict]) -> None:
    if not tasks:
        print("No tasks yet.")
        return
    for i, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"{i}. [{status}] {task['title']}")


def main() -> None:
    tasks = load_tasks()

    while True:
        print("\n1. View  2. Add  3. Toggle Done  4. Delete  5. Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("Task title: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
        elif choice == "3":
            show_tasks(tasks)
            try:
                idx = int(input("Task number: ")) - 1
                tasks[idx]["done"] = not tasks[idx]["done"]
                save_tasks(tasks)
            except (ValueError, IndexError):
                print("Invalid task number.")
        elif choice == "4":
            show_tasks(tasks)
            try:
                idx = int(input("Task number to delete: ")) - 1
                tasks.pop(idx)
                save_tasks(tasks)
            except (ValueError, IndexError):
                print("Invalid task number.")
        elif choice == "5":
            break
        else:
            print("Pick 1-5.")


if __name__ == "__main__":
    main()
import json
import sys

FILE = "todos.json"


def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save(items):
    with open(FILE, "w") as f:
        json.dump(items, f, indent=2)


def main():
    items = load()
    args = sys.argv[1:]
    if not args or args[0] == "list":
        for i, t in enumerate(items, 1):
            mark = "x" if t["done"] else " "
            print(f"{i}. [{mark}] {t['text']}")
    elif args[0] == "add":
        items.append({"text": " ".join(args[1:]), "done": False})
        save(items)
    elif args[0] == "done":
        items[int(args[1]) - 1]["done"] = True
        save(items)
    else:
        print("Usage: todo.py [list | add <text> | done <n>]")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""A tiny command-line to-do list that stores tasks in a JSON file."""
import argparse
import json
import sys
from pathlib import Path

DEFAULT_FILE = Path("todos.json")


def load(path=DEFAULT_FILE):
    path = Path(path)
    if not path.exists():
        return []
    with path.open() as f:
        return json.load(f)


def save(items, path=DEFAULT_FILE):
    with Path(path).open("w") as f:
        json.dump(items, f, indent=2)


def _index(items, number):
    if not 1 <= number <= len(items):
        raise IndexError(number)
    return number - 1


def add(items, text):
    items.append({"text": text, "done": False})
    return items


def mark_done(items, number):
    items[_index(items, number)]["done"] = True
    return items


def remove(items, number):
    items.pop(_index(items, number))
    return items


def clear_done(items):
    return [t for t in items if not t["done"]]


def format_items(items):
    if not items:
        return "No tasks yet."
    lines = []
    for i, t in enumerate(items, 1):
        mark = "x" if t["done"] else " "
        lines.append(f"{i}. [{mark}] {t['text']}")
    return "\n".join(lines)


def build_parser():
    parser = argparse.ArgumentParser(description="A tiny to-do list.")
    parser.add_argument("--file", default=str(DEFAULT_FILE), help="path to the JSON file")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("list", help="show all tasks")
    p = sub.add_parser("add", help="add a task")
    p.add_argument("text", nargs="+")
    for name in ("done", "remove"):
        p = sub.add_parser(name, help=f"{name} a task by its number")
        p.add_argument("number", type=int)
    sub.add_parser("clear", help="delete all finished tasks")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    items = load(args.file)
    try:
        if args.command == "add":
            add(items, " ".join(args.text))
        elif args.command == "done":
            mark_done(items, args.number)
        elif args.command == "remove":
            remove(items, args.number)
        elif args.command == "clear":
            items = clear_done(items)
        else:
            print(format_items(items))
            return 0
    except IndexError:
        print("No task with that number.", file=sys.stderr)
        return 1
    save(items, args.file)
    print(format_items(items))
    return 0


if __name__ == "__main__":
    sys.exit(main())

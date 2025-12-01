#!/usr/bin/env python3

import sys

tasks_file = "tasks.txt"


def load_tasks():
    try:
        with open(tasks_file, "r", encoding="utf-8") as f:
            tasks = [t for t in f.read().splitlines() if t.strip()]
        return tasks
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open(tasks_file, "w", encoding="utf-8") as f:
        f.write("\n".join(tasks))


def add_task(text):
    tasks = load_tasks()
    tasks.append(text)
    save_tasks(tasks)


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("Нет задач.")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")


def remove_task(task_id):
    tasks = load_tasks()
    if not tasks:
        print("Список задач пуст.")
        return
    if 1 <= task_id <= len(tasks):
        del tasks[task_id - 1]
        save_tasks(tasks)
    else:
        print("Неверный номер задачи.")


def clear_tasks():
    save_tasks([])
    print("Все задачи удалены.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: todo.py add <task> | list | remove <id> | clear")
        sys.exit(1)

    action = sys.argv[1]

    if action == "add":
        if len(sys.argv) < 3:
            print("No task provided")
            sys.exit(1)
        add_task(" ".join(sys.argv[2:]))

    elif action == "list":
        list_tasks()

    elif action == "remove":
        if len(sys.argv) < 3:
            print("No task id provided")
            sys.exit(1)
        try:
            remove_task(int(sys.argv[2]))
        except ValueError:
            print("ID должен быть числом.")

    elif action == "clear":
        clear_tasks()

    else:
        print(f"Unknown command: {action}")
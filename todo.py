tasks = []

def add_task(tasks, text):
    tasks.append({"text": text, "done": False})
    return tasks

if __name__ == "__main__":
    add_task(tasks, "Тестовая задача")
    def list_tasks(tasks):
        if not tasks:
        print("Список задач пуст.")
        return
    for i, task in enumerate(tasks, 1):
        status = "✓" if task["done"] else " "
        print(f"{i}. [{status}] {task['text']}")
        print(tasks)
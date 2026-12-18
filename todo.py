tasks = []

def add_task(tasks, text):
    tasks.append({"text": text, "done": False})
    return tasks

if __name__ == "__main__":
    add_task(tasks, "Тестовая задача")
    def list_tasks(tasks):
        def complete_task(tasks, index):
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
    else:
        print("Неверный номер задачи.")
        print(tasks)
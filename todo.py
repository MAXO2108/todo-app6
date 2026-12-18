tasks = []

def add_task(tasks, text):
    tasks.append({"text": text, "done": False})
    return tasks

if __name__ == "__main__":
    add_task(tasks, "Тестовая задача")
    def list_tasks(tasks):
        print(tasks)
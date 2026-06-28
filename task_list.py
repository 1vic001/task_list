from datetime import datetime
import json

class TaskList:
    def __init__(self):
        self.tasks = []

    def save(self):
        save_file = {"tasks":[task.to_dict() for task in self.tasks]}
        with open("task_list.json", "w") as file:
            json.dump(save_file, file, indent=4)

    def load(self):
        try:
            with open("task_list.json", "r") as file:
                data = json.load(file)
                self.tasks.extend(Task.from_dict(task) for task in data["tasks"])
        except FileNotFoundError:
            print("No save files available")

    def add_task(self, task):
        self.tasks.append(task)

    def complete_task(self, task):
        if task:
            if task in self.tasks:
                task.is_done = True
            else:
                print("Task not found")
        else:
            print("Task doesn't exist")

    def show_tasks(self):
        sorted_list = sorted(self.tasks, key=lambda t: t.deadline)
        due_list = [task for task in sorted_list if not task.is_done]
        done_list = [task for task in sorted_list if task.is_done]

        print("Due:")
        for index, task in enumerate(due_list):
            print(f"{index+1}. {task.name}, {task.deadline.strftime('%d-%m-%Y')}")

        print("\nDone:")
        for index, task in enumerate(done_list):
            print(f"{index + 1}. {task.name}, {task.deadline.strftime('%d-%m-%Y')} ✔️")
        print()

class Task:
    def __init__(self, name, day, month, year):
        self.name = name
        self.deadline = datetime(int(year), int(month), int(day))
        self.is_done = False

    def to_dict(self):
        data = {"name":self.name, "deadline":self.deadline.strftime("%d-%m-%Y"), "is_done":self.is_done}
        return data

    @classmethod
    def from_dict(cls, data):
        deadline = datetime.strptime(data["deadline"], "%d-%m-%Y")
        task = cls(data["name"], deadline.day, deadline.month, deadline.year)
        task.is_done = data["is_done"]
        return task

def main():
    tasklist = TaskList()
    tasklist.load()
    while True:
        print("1. add task")
        print("2. complete task")
        print("3. show tasks")
        print("4. save and quit")
        choice = input("Enter choice: ")
        match choice:
            case "1":
                task_name = input("Enter task name: ")
                day = input("Enter day: ")
                month = input("Enter month: ")
                year = input("Enter year: ")
                if day.isdigit() and month.isdigit() and year.isdigit():
                    tasklist.add_task(Task(task_name, day, month, year))
                else:
                    print("Day, month and year must be numbers")
                    continue
            case "2":
                task_name = input("Enter task name: ")
                tasklist.complete_task(next((task for task in tasklist.tasks if task.name == task_name), None))
            case "3":
                tasklist.show_tasks()
            case "4":
                tasklist.save()
                break
            case _:
                print("Invalid option")


if __name__ == "__main__":
    main()
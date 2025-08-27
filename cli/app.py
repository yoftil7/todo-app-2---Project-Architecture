import sys
from services.task_service import TaskService
from storage.storage import Storage


def main():
    storage = Storage()
    service = TaskService(storage)

    if len(sys.argv) < 2:
        print("\nUsage: python app.py [add|list|delete|complete] ...\n")
        return

    command = sys.argv[1].lower()

    if command == "add":
        # description = input("Task description: ").strip()
        description = " ".join(sys.argv[2:])
        task = service.add_task(description)
        print(f"Task added: {task}")

    elif command == "list":
        for task in service.list_all():
            print(task)

    elif command == "delete":
        task_id = int(sys.argv[2])
        service.delete_task(task_id)
        print(f"Task ID: {task_id} - deleted")

    elif command == "complete":
        task_id = int(sys.argv[2])
        task = service.complete_task(task_id)
        print(f"Task ID - {task_id}, is marked completed")

    else:
        print("Unknown command")


if __name__ == "__main__":
    main()

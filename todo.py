tasks = []

def show_tasks():
    if not tasks:
        print("Список задач пуст!")
    else:
        print("\nТекущие задачи:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
    print()

def add_task():
    task = input("Введите задачу: ")
    tasks.append(task)
    print(f"Задача '{task}' добавлена!\n")

def delete_task():
    show_tasks()
    if tasks:
        num = int(input("Введите номер задачи для удаления: "))
        if 0 < num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Задача '{removed}' удалена!\n")
        else:
            print("Неверный номер задачи.\n")

def main():
    while True:
        print("Меню:")
        print("1. Показать задачи")
        print("2. Добавить задачу")
        print("3. Удалить задачу")
        print("4. Выйти")
        choice = input("Выберите действие: ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            print("Выход...")
            break
        else:
            print("Неверный выбор!\n")

if __name__ == "__main__":
    main()

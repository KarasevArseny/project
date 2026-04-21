import datetime

def reminder_app():
    print("Добро пожаловать в приложение-напоминалку!")
    print("-" * 40)

    tasks = []  # Список для хранения задач

    while True:
        print("\nВыберите действие:")
        print("1. Добавить новую задачу")
        print("2. Показать все задачи")
        print("3. Удалить задачу")
        print("4. Выйти")

        choice = input("\nВаш выбор (1-4): ")

        if choice == '1':
            # Добавляем новую задачу
            task = input("Введите описание задачи: ")
            date_input = input("Введите дату и время напоминания (ГГГГ-ММ-ДД ЧЧ:ММ): ")

            try:
                reminder_time = datetime.datetime.strptime(date_input, "%Y-%m-%d %H:%M")
                tasks.append({
                    'task': task,
                    'time': reminder_time
                })
                print("Задача успешно добавлена!")
            except ValueError:
                print("Неверный формат даты. Используйте ГГГГ-ММ-ДД ЧЧ:ММ")

        elif choice == '2':
            # Показываем все задачи
            if not tasks:
                print("У вас пока нет сохранённых задач.")
            else:
                print("\nВаши задачи:")
                print("-" * 50)
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task['task']}")
                    print(f"   Напоминание: {task['time'].strftime('%d.%m.%Y %H:%M')}")
                    print("-" * 50)

        elif choice == '3':
            # Удаляем задачу
            if not tasks:
                print("Нет задач для удаления.")
                continue

            try:
                task_num = int(input("Введите номер задачи для удаления: ")) - 1
                if 0 <= task_num < len(tasks):
                    removed_task = tasks.pop(task_num)
                    print(f"Задача '{removed_task['task']}' удалена!")
                else:
                    print("Неверный номер задачи.")
            except ValueError:
                print("Введите корректный номер.")

        elif choice == '4':
            print("До новых встреч! Сохраняйте продуктивность!")
            break

        else:
            print("Неверный выбор. Введите число от 1 до 4.")

# Запускаем приложение
reminder_app()

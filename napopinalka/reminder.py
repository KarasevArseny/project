import datetime
from typing import Optional, List, Dict

import pytz


class ReminderApp:
    """Приложение-напоминалка."""

    def __init__(self, timezone: str = "Europe/Moscow") -> None:
        """
        Инициализация приложения.

        Args:
            timezone: Название часового пояса (например, 'Europe/Moscow').
        """
        self.tasks: List[Dict] = []  # Список задач
        self.tz = pytz.timezone(timezone)

    def get_current_time(self) -> datetime.datetime:
        """Возвращает текущее время в часовом поясе приложения."""
        return datetime.datetime.now(self.tz)

    def parse_date(self, date_str: str) -> Optional[datetime.datetime]:
        """
        Преобразует строку в дату с учётом часового пояса.

        Args:
            date_str: Строка в формате 'ГГГГ-ММ-ДД ЧЧ:ММ'

        Returns:
            Объект datetime или None при ошибке.
        """
        try:
            naive = datetime.datetime.strptime(date_str, "%Y-%m-%d %H:%M")
            return self.tz.localize(naive)
        except ValueError:
            return None

    def add_task(self, description: str, date_str: str) -> bool:
        """
        Добавляет новую задачу.

        Args:
            description: Описание задачи.
            date_str: Дата и время напоминания.

        Returns:
            True если успешно, False если ошибка.
        """
        reminder_time = self.parse_date(date_str)
        if reminder_time is None:
            return False

        self.tasks.append({
            "description": description,
            "reminder_time": reminder_time,
            "created_at": self.get_current_time()
        })
        return True

    def get_all_tasks(self) -> List[Dict]:
        """Возвращает список всех задач."""
        return self.tasks.copy()

    def remove_task(self, num: int) -> bool:
        """
        Удаляет задачу по номеру (начиная с 1).

        Args:
            num: Номер задачи.

        Returns:
            True если удалено, False если номер неверный.
        """
        if 1 <= num <= len(self.tasks):
            self.tasks.pop(num - 1)
            return True
        return False

    def run(self) -> None:
        """Запускает главный цикл приложения."""
        self._print_welcome()

        while True:
            self._print_menu()
            choice = input("\nВаш выбор (1-4): ").strip()

            if choice == "1":
                self._add_task()
            elif choice == "2":
                self._show_tasks()
            elif choice == "3":
                self._remove_task()
            elif choice == "4":
                self._exit_app()
                break
            else:
                print("Неверный выбор. Введите 1, 2, 3 или 4.")

    def _print_welcome(self) -> None:
        """Выводит приветствие."""
        print("\n" + "=" * 50)
        print("   ПРИЛОЖЕНИЕ-НАПОМИНАЛКА ")
        print("=" * 50)
        print(f"\nЧасовой пояс: {self.tz.zone}")
        print(f"Текущее время: {self.get_current_time().strftime('%d.%m.%Y %H:%M:%S')}\n")

    def _print_menu(self) -> None:
        """Выводит меню."""
        print("\n" + "-" * 40)
        print("Выберите действие:")
        print("1. Добавить задачу")
        print("2. Показать все задачи")
        print("3. Удалить задачу")
        print("4. Выйти")
        print("-" * 40)

    def _add_task(self) -> None:
        """Добавляет новую задачу."""
        print("\n Добавление задачи")
        desc = input("Описание: ").strip()

        if not desc:
            print("Описание не может быть пустым.")
            return

        print("Формат: ГГГГ-ММ-ДД ЧЧ:ММ (например, 2025-12-31 23:59)")
        date_str = input("Дата и время: ").strip()

        if self.add_task(desc, date_str):
            print("Задача добавлена!")
        else:
            print("Неверный формат даты.")

    def _show_tasks(self) -> None:
        """Показывает все задачи."""
        if not self.tasks:
            print("\nНет сохранённых задач.")
            return

        print("\nВАШИ ЗАДАЧИ:")
        print("-" * 50)

        for i, task in enumerate(self.tasks, 1):
            print(f"\n{i}. {task['description']}")
            print(f"   Напоминание: {task['reminder_time'].strftime('%d.%m.%Y %H:%M')}")
            print(f"   Создана: {task['created_at'].strftime('%d.%m.%Y %H:%M')}")

        print("\n" + "-" * 50)

    def _remove_task(self) -> None:
        """Удаляет задачу."""
        if not self.tasks:
            print("\n📭 Нет задач для удаления.")
            return

        self._show_tasks()

        try:
            num = int(input("\nВведите номер задачи для удаления: "))
            if self.remove_task(num):
                print("Задача удалена!")
            else:
                print("Неверный номер.")
        except ValueError:
            print("Введите число.")

    def _exit_app(self) -> None:
        """Завершает работу."""
        print("\nДо свидания! Будьте продуктивны!")
        print("=" * 50 + "\n")


def main() -> None:
    """Точка входа."""
    import sys

    # Можно указать часовой пояс через аргумент командной строки
    tz = "Europe/Moscow"
    if len(sys.argv) > 1:
        tz = sys.argv[1]

    try:
        app = ReminderApp(tz)
        app.run()
    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()
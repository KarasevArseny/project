"""Модульные тесты для приложения-напоминалки."""

import pytest
from reminder import ReminderApp


def test_add_task_success():
    """Проверка успешного добавления задачи."""
    app = ReminderApp("Europe/Moscow")
    result = app.add_task("Купить хлеб", "2025-12-31 10:00")
    assert result is True
    assert len(app.get_all_tasks()) == 1


def test_add_task_fail_wrong_date():
    """Проверка добавления с неверной датой."""
    app = ReminderApp()
    result = app.add_task("Купить хлеб", "неправильная дата")
    assert result is False
    assert len(app.get_all_tasks()) == 0


def test_add_task_fail_empty_description():
    """Проверка добавления с пустым описанием."""
    app = ReminderApp()
    result = app.add_task("", "2025-12-31 10:00")
    assert result is False
    assert len(app.get_all_tasks()) == 0


def test_remove_task_success():
    """Проверка успешного удаления."""
    app = ReminderApp()
    app.add_task("Задача 1", "2025-12-31 10:00")
    app.add_task("Задача 2", "2025-12-31 11:00")

    assert app.remove_task(1) is True
    assert len(app.get_all_tasks()) == 1
    assert app.get_all_tasks()[0]["description"] == "Задача 2"


def test_remove_task_invalid_number():
    """Проверка удаления с неверным номером."""
    app = ReminderApp()
    app.add_task("Задача 1", "2025-12-31 10:00")

    assert app.remove_task(5) is False
    assert len(app.get_all_tasks()) == 1


def test_remove_task_from_empty():
    """Проверка удаления из пустого списка."""
    app = ReminderApp()
    assert app.remove_task(1) is False


def test_get_all_tasks_returns_copy():
    """Проверка, что get_all_tasks возвращает копию."""
    app = ReminderApp()
    app.add_task("Задача", "2025-12-31 10:00")

    tasks = app.get_all_tasks()
    tasks.clear()

    assert len(app.get_all_tasks()) == 1


def test_parse_date_valid():
    """Проверка парсинга корректной даты."""
    app = ReminderApp("Europe/Moscow")
    result = app.parse_date("2025-12-31 23:59")

    assert result is not None
    assert result.year == 2025
    assert result.month == 12
    assert result.day == 31
    assert result.hour == 23
    assert result.minute == 59


def test_parse_date_invalid():
    """Проверка парсинга некорректной даты."""
    app = ReminderApp()
    result = app.parse_date("31.12.2025 23:59")
    assert result is None


def test_timezone():
    """Проверка работы с часовыми поясами."""
    app1 = ReminderApp("Europe/Moscow")
    app2 = ReminderApp("Asia/Yekaterinburg")

    assert app1.tz.zone == "Europe/Moscow"
    assert app2.tz.zone == "Asia/Yekaterinburg"
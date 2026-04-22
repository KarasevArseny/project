# Приложение-напоминалка

Простое консольное приложение для управления задачами с напоминаниями и поддержкой часовых поясов.

## Возможности

- Добавление задач с датой и временем
- Просмотр всех задач
- Удаление задач
- Поддержка часовых поясов

## Установка и запуск

### 1. Создание виртуального окружения

bash
python -m venv .venv

### 2. Активация окружения
Windows:

.venv\bin\activate

### 3. Установка зависимостей
bash
pip install -r requirements.txt

### 4. Запуск приложения
С часовым поясом по умолчанию (Москва):

bash
python reminder.py
С другим часовым поясом:

bash
python reminder.py Asia/Yekaterinburg
python reminder.py America/New_York
### 5. Запуск тестов
bash
pytest test_reminder.py -v

### Скриншоты

![Запуск](test0.png)

![Запуск](test1.png)
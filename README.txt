# YouGile Автотесты

Автоматизация тестирования API и UI для платформы YouGile.

## 📋 Задача

Разработать набор автотестов для проверки основного функционала платформы YouGile:

### API тесты:
- Получение списка проектов
- Создание нового проекта
- Получение списка досок
- Создание доски в проекте
- Изменение названия доски

### UI тесты:
- Создание проекта
- Создание колонки
- Создание задачи
- Удаление колонки
- Создание доски

## 📁 Структура проекта
├── Page/
│ ├── API_page.py # API методы для работы с YouGile
│ ├── UI_page.py # UI методы для работы с YouGile
│ └── auth_page.py # Методы авторизации
├── tests/
│ ├── test_api_yougile.py # API тесты
│ └── test_ui_yougile.py # UI тесты
├── conftest.py # Фикстуры для pytest
├── config.py # Конфигурация (URL, API ключи)
├── requirements.txt # Зависимости проекта
└── README.md # Документация

## Установка зависимостей
pip install -r requirements.txt

## Запуск тестов:
# Запуск всех тестов:
pytest

# Запуск API тестов:
pytest tests/test_api_yougile.py

# Запуск UI тестов:
pytest tests/test_ui_yougile.py

# Запустить с маркерами
pytest -m "api" -v
pytest -m "ui" -v

## Запуск с генерацией Allure отчета:
# Установка allure-pytest
pip install allure-pytest

# Запуск тестов с сохранением результатов
pytest --alluredir=allure-results

# Генерация и открытие отчета
allure generate allure-results -o allure-report --clean
allure open allure-report

# Или быстрый просмотр
allure serve allure-results

## 🛠 Технологии

- Python 3.14+
- Pytest - фреймворк для тестирования
- Selenium WebDriver - UI автоматизация
- Requests - API тестирование
- Allure - генерация отчетов

## Отчёт по ручному тестированию:
https://danervs.yonote.ru/share/523c571e-f6a8-4585-86d1-9f9a6e774bc6
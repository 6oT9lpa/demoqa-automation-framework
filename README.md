# DemoQA UI Automation

Проект содержит UI-автотесты для сайта [DemoQA](https://demoqa.com/) и небольшой тестовый фреймворк поверх `pytest` и `selenium`.

Основная цель проекта: держать тесты читаемыми, а работу с браузером, ожиданиями, элементами, страницами и тестовыми данными вынести в переиспользуемые слои.

## Стек

- Python 3.10+
- pytest
- Selenium WebDriver
- Page Object / Form Object подход
- JSON-конфигурация и JSON-тестовые данные

## Структура проекта

```text
data/
  config.json             # настройки браузера, URL и ожиданий
  test_data.json          # данные для тестовых сценариев

framework/
  core/                   # Browser, фабрики драйверов, настройки, логирование
  elements/               # обертки над UI-элементами: Button, Input, TextElement, Image
  forms/                  # объектные модели модальных форм
  models/                 # dataclass-модели конфигурации
  pages/                  # Page Objects для страниц DemoQA
  utils/                  # ожидания, JS-действия, XPath helpers, работа с окнами

tests/
  test_alerts.py          # проверки JavaScript alerts
  test_date_picker.py     # проверки Date Picker
  test_files.py           # загрузка и скачивание файла
  test_handles.py         # работа с вкладками и окнами браузера
  test_iframes.py         # проверки iframe и nested iframe
  test_tables.py          # добавление и удаление записей в Web Tables
  test_widgets.py         # проверки Slider и Progress Bar
  utils/                  # тестовые helpers, включая логирование шагов
```

## Установка

1. Создайте и активируйте виртуальное окружение:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Установите зависимости:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3. Убедитесь, что установлен браузер, указанный в `data/config.json`.

По умолчанию используется Chrome. Также поддерживается Edge.

## Конфигурация

Основные настройки находятся в `data/config.json`:

```json
{
  "base_url": "https://demoqa.com/",
  "browser": "chrome",
  "incognito": true,
  "implicit_wait": 0,
  "explicit_wait": 10,
  "browser_arguments": [
    "--lang=en-US"
  ]
}
```

Описание полей:

- `base_url`: базовый URL тестируемого сайта.
- `browser`: браузер для запуска тестов. Доступные значения: `chrome`, `edge`.
- `incognito`: запускать браузер в приватном режиме.
- `implicit_wait`: неявное ожидание Selenium.
- `explicit_wait`: стандартное явное ожидание для `Waiter`.
- `browser_arguments`: дополнительные аргументы браузера.

Тестовые данные хранятся в `data/test_data.json` и сгруппированы по сценариям: `alerts`, `iframes`, `handles`, `tables`, `widgets`.

## Запуск тестов

Запустить все тесты:

```powershell
pytest
```

Запустить тесты с кратким выводом:

```powershell
pytest -q
```

Запустить один файл:

```powershell
pytest tests/test_alerts.py
```

Запустить один тест:

```powershell
pytest tests/test_tables.py::test_tables
```

Проверить, какие тесты будут собраны, без запуска браузера:

```powershell
pytest --collect-only -q
```

## Логи и временные файлы

Логи пишутся в директорию `logs/`. Она исключена из Git.

Тест загрузки файлов использует директорию `downloads/`. Она также исключена из Git, потому что содержит временные артефакты выполнения тестов.

## Архитектура

Проект разделен на несколько уровней.

`framework/core` отвечает за создание браузера, чтение конфигурации и базовое логирование. `BrowserFactory` выбирает нужный WebDriver по значению `browser` из конфига.

`framework/elements` содержит типизированные обертки над Selenium WebElement. Тесты и Page Objects работают с `Button`, `Input`, `TextElement`, `Image`, а не с сырыми локаторами напрямую.

`framework/pages` содержит Page Objects. Каждый Page Object описывает уникальный элемент страницы и действия пользователя на этой странице.

`framework/forms` содержит Form Objects для модальных окон и форм. Например, `RegistrationForm` используется в тестах Web Tables.

`framework/utils` содержит общие инструменты: явные ожидания, JavaScript click, безопасные XPath literals и работу с окнами браузера.

`tests` содержит только тестовые сценарии и высокоуровневые проверки. Детали Selenium-локаторов и механика взаимодействия с UI остаются в Page Objects.

## Правила добавления нового сценария

1. Добавьте или расширьте Page Object в `framework/pages`.
2. Если сценарий работает с модальной формой, добавьте Form Object в `framework/forms`.
3. Если нужны новые тестовые данные, добавьте отдельную секцию в `data/test_data.json`.
4. Создайте отдельный тестовый файл в `tests/`, если сценарий относится к новой функциональной области.
5. Не дублируйте Selenium-логику в тестах. В тесте должны быть шаги сценария и assertions, а низкоуровневые действия должны жить во фреймворке.
6. Для навигации по левому меню используйте `LeftMenuPage`.
7. Для ожиданий используйте `Waiter`, а не `time.sleep`, кроме случаев, когда нужно короткое polling-ожидание внутри специализированного helper.

## Существующие сценарии

| Файл | Что проверяет |
| --- | --- |
| `tests/test_alerts.py` | Simple alert, timer alert, confirm alert, prompt alert |
| `tests/test_iframes.py` | Nested Frames и обычные Frames |
| `tests/test_handles.py` | Открытие новой вкладки, переключение окон, возврат на исходную вкладку |
| `tests/test_tables.py` | Добавление и удаление пользователей в Web Tables |
| `tests/test_files.py` | Скачивание файла и загрузка скачанного файла обратно |
| `tests/test_date_picker.py` | Текущая дата и выбор ближайшего будущего 29 февраля |
| `tests/test_widgets.py` | Slider и Progress Bar |

## Полезные команды

Проверить состояние Git:

```powershell
git status --short
```

Посмотреть последние коммиты:

```powershell
git log --oneline -10
```

Очистить локальные временные файлы тестов:

```powershell
Remove-Item -Recurse -Force .pytest_cache, downloads, logs -ErrorAction SilentlyContinue
```

## Troubleshooting

Если браузер не запускается, проверьте:

- браузер установлен локально;
- значение `browser` в `data/config.json` равно `chrome` или `edge`;
- зависимости установлены в активное виртуальное окружение;
- тесты запускаются из корня проекта.

Если элемент не находится, сначала проверьте, что нужная страница действительно открыта и соответствующий пункт меню раскрыт через `LeftMenuPage`.

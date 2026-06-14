# Invoice PDF Generator

CLI-приложение на Python для генерации PDF-счетов из CSV и JSON данных с использованием HTML-шаблонов.

## Описание проекта

**Invoice PDF Generator** — это консольное приложение, которое читает данные о счетах из файлов CSV или JSON, подставляет их в HTML-шаблон через Jinja2 и создаёт готовый PDF-документ с помощью WeasyPrint. Поддерживается кириллица и автоматическое открытие PDF после генерации.

## Возможности

- Интерактивное консольное меню с выбором файла данных, шаблона и счёта
- Поддержка форматов CSV и JSON
- Группировка строк CSV по `invoice_id` в один счёт с несколькими позициями
- Два готовых HTML-шаблона: простой и современный
- Корректное отображение русского текста через шрифт DejaVu Sans
- Автоматическое открытие PDF на Windows, macOS и Linux
- Понятные сообщения об ошибках без traceback

## Структура проекта

```
invoice-pdf-generator/
├── main.py                  # Точка входа
├── requirements.txt         # Зависимости
├── README.md
├── .gitignore
├── data/
│   ├── invoices.csv         # Тестовые данные (CSV)
│   └── invoices.json        # Тестовые данные (JSON)
├── templates/
│   ├── simple_invoice.html  # Простой шаблон
│   └── modern_invoice.html  # Современный шаблон
├── output/                  # Сгенерированные PDF
├── assets/
│   └── fonts/
│       └── DejaVuSans.ttf   # Шрифт для кириллицы
└── src/
    ├── __init__.py
    ├── console_menu.py      # Консольное меню
    ├── data_loader.py       # Загрузка CSV/JSON
    ├── file_opener.py       # Открытие PDF в ОС
    ├── pdf_generator.py     # Генерация PDF
    ├── template_renderer.py # Рендеринг Jinja2
    └── validators.py        # Проверки
```

## Установка

```bash
python -m venv venv
```

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

```bash
pip install -r requirements.txt
```

> **WeasyPrint на Windows:** может потребоваться установка [GTK3 runtime](https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases). Следуйте [официальной документации WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#installation).

## Запуск

```bash
python main.py
```

Приложение предложит выбрать:

1. Файл данных (CSV или JSON)
2. HTML-шаблон
3. Идентификатор счёта (`invoice_id`)

PDF сохранится в папку `output/` и откроется автоматически.

## Формат CSV

Каждая строка — одна позиция товара или услуги. Строки с одинаковым `invoice_id` объединяются в один счёт.

```csv
invoice_id,company,client,date,product,qty,price
INV-001,ООО Ромашка,Иван Иванов,2026-06-14,Консультация,2,1500
INV-001,ООО Ромашка,Иван Иванов,2026-06-14,Настройка,1,3000
```

- Сумма позиции: `qty × price`
- Итого: сумма всех позиций счёта

## Формат JSON

```json
[
  {
    "invoice_id": "INV-101",
    "company": "ООО Ромашка",
    "client": "Мария Соколова",
    "date": "2026-06-14",
    "items": [
      { "product": "Консультация", "qty": 2, "price": 1500 }
    ]
  }
]
```

## Как добавить HTML-шаблон

1. Создайте файл `.html` в папке `templates/`
2. Используйте Jinja2-плейсхолдеры:

```html
{{ invoice.invoice_id }}
{{ invoice.company }}
{{ invoice.client }}
{{ invoice.date }}
{{ invoice.total }}

{% for item in invoice.items %}
  {{ item.product }}
  {{ item.qty }}
  {{ item.price }}
  {{ item.amount }}
{% endfor %}
```

3. Подключите шрифт для кириллицы:

```css
@font-face {
  font-family: "DejaVu Sans";
  src: url("../assets/fonts/DejaVuSans.ttf");
}
body { font-family: "DejaVu Sans", sans-serif; }
```

4. Перезапустите приложение — новый шаблон появится в меню автоматически.

## Как работает генерация PDF

1. Данные загружаются из CSV или JSON и приводятся к единой структуре
2. Jinja2 подставляет данные в выбранный HTML-шаблон
3. WeasyPrint конвертирует HTML в PDF с `base_url`, указывающим на корень проекта (для загрузки шрифтов и стилей)
4. PDF сохраняется в `output/invoice_<ID>.pdf`
5. Файл открывается через системное приложение по умолчанию

## Возможные ошибки

| Сообщение | Причина | Решение |
|-----------|---------|---------|
| В папке /data нет CSV или JSON файлов | Пустая папка `data/` | Добавьте `.csv` или `.json` файл |
| В папке /templates нет HTML-шаблонов | Пустая папка `templates/` | Добавьте `.html` шаблон |
| Не удалось прочитать CSV / JSON | Повреждённый или неверный формат | Проверьте структуру файла |
| В файле не найден invoice_id | Нет данных или пустые ID | Заполните поле `invoice_id` |
| Выбранный invoice_id не найден | Внутренняя ошибка выбора | Перезапустите приложение |
| Не найден шрифт DejaVuSans.ttf | Отсутствует файл шрифта | Добавьте `DejaVuSans.ttf` в `assets/fonts/` |
| Не удалось создать PDF | Ошибка WeasyPrint | Проверьте шаблон и зависимости GTK |
| Не удалось открыть PDF автоматически | Нет программы для PDF | Откройте файл из `output/` вручную |

---

**Invoice PDF Generator** · Python 3.10+ · WeasyPrint · Jinja2

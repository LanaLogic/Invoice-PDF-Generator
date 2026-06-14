"""Интерактивное консольное меню."""

from __future__ import annotations

from pathlib import Path


def print_header() -> None:
    """Выводит заголовок приложения."""
    line = "=" * 50
    print()
    print(line)
    print("  Invoice PDF Generator")
    print(line)
    print()


def choose_from_list(title: str, items: list[Path | str]) -> int:
    """
    Показывает нумерованный список и возвращает индекс выбранного элемента.

    Повторяет запрос при некорректном вводе.
    """
    while True:
        print(title)
        print("-" * len(title))
        for index, item in enumerate(items, start=1):
            label = item.name if isinstance(item, Path) else str(item)
            print(f"  {index}. {label}")
        print()

        choice = input("Введите номер: ").strip()
        if not choice.isdigit():
            print_error("Введите число из списка.")
            print()
            continue

        selected = int(choice)
        if 1 <= selected <= len(items):
            print()
            return selected - 1

        print_error(f"Выберите число от 1 до {len(items)}.")
        print()


def print_success(message: str) -> None:
    """Выводит сообщение об успехе."""
    print(f"[OK] {message}")


def print_error(message: str) -> None:
    """Выводит сообщение об ошибке."""
    print(f"[ОШИБКА] {message}")

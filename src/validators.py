"""Проверка директорий, файлов и данных счетов."""

from __future__ import annotations

from pathlib import Path
from typing import Any


REQUIRED_DIRS = ("data", "templates", "output", "assets/fonts")


def ensure_directories(project_root: Path) -> None:
    """Создаёт обязательные директории проекта, если они отсутствуют."""
    for dir_name in REQUIRED_DIRS:
        (project_root / dir_name).mkdir(parents=True, exist_ok=True)


def validate_required_files(project_root: Path) -> None:
    """Проверяет наличие шрифта DejaVu Sans."""
    font_path = project_root / "assets" / "fonts" / "DejaVuSans.ttf"
    if not font_path.is_file():
        raise FileNotFoundError(
            "Не найден шрифт DejaVuSans.ttf. Добавьте файл в assets/fonts/"
        )


def validate_invoice_data(invoice: dict[str, Any]) -> None:
    """Проверяет, что счёт содержит обязательные поля."""
    required_fields = ("invoice_id", "company", "client", "date", "items", "total")
    for field in required_fields:
        if field not in invoice:
            raise ValueError(f"В данных счёта отсутствует поле: {field}")

    if not invoice["items"]:
        raise ValueError("Счёт не содержит позиций товаров или услуг")

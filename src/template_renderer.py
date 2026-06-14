"""Рендеринг HTML-шаблонов через Jinja2."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape


def get_template_files(templates_dir: Path) -> list[Path]:
    """Возвращает список HTML-шаблонов в указанной директории."""
    return sorted(
        f for f in templates_dir.iterdir()
        if f.is_file() and f.suffix.lower() == ".html"
    )


def _to_namespace(data: Any) -> Any:
    """Преобразует dict в SimpleNamespace для корректного доступа через точку в Jinja2."""
    if isinstance(data, dict):
        return SimpleNamespace(**{key: _to_namespace(value) for key, value in data.items()})
    if isinstance(data, list):
        return [_to_namespace(item) for item in data]
    return data


def render_template(template_path: Path, invoice: dict[str, Any]) -> str:
    """Подставляет данные счёта в HTML-шаблон и возвращает HTML-строку."""
    env = Environment(
        loader=FileSystemLoader(template_path.parent),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = env.get_template(template_path.name)
    return template.render(invoice=_to_namespace(invoice))

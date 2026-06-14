"""Генерация PDF из HTML через WeasyPrint."""

from __future__ import annotations

from pathlib import Path


def generate_pdf(html_content: str, output_path: Path, base_url: str) -> None:
    """Создаёт PDF-файл из HTML-содержимого."""
    try:
        from weasyprint import HTML
    except OSError as exc:
        raise RuntimeError(
            "Не удалось создать PDF: не установлены системные библиотеки WeasyPrint "
            "(на Windows установите GTK3 Runtime — см. README.md)"
        ) from exc

    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        HTML(string=html_content, base_url=base_url).write_pdf(str(output_path))
    except Exception as exc:
        raise RuntimeError("Не удалось создать PDF") from exc

"""Invoice PDF Generator — точка входа."""

from __future__ import annotations

import sys
from pathlib import Path

from src.console_menu import (
    choose_from_list,
    print_error,
    print_header,
    print_success,
)
from src.data_loader import (
    get_data_files,
    get_invoice_by_id,
    get_invoice_ids,
    load_data_file,
)
from src.file_opener import open_file
from src.pdf_generator import generate_pdf
from src.template_renderer import get_template_files, render_template
from src.validators import (
    ensure_directories,
    validate_invoice_data,
    validate_required_files,
)

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
TEMPLATES_DIR = PROJECT_ROOT / "templates"
OUTPUT_DIR = PROJECT_ROOT / "output"


def main() -> int:
    """Запускает интерактивное CLI-приложение."""
    print_header()

    try:
        ensure_directories(PROJECT_ROOT)
        validate_required_files(PROJECT_ROOT)

        data_files = get_data_files(DATA_DIR)
        if not data_files:
            print_error("В папке /data нет CSV или JSON файлов")
            return 1

        template_files = get_template_files(TEMPLATES_DIR)
        if not template_files:
            print_error("В папке /templates нет HTML-шаблонов")
            return 1

        data_index = choose_from_list("Выберите файл данных:", data_files)
        selected_data_file = data_files[data_index]

        template_index = choose_from_list("Выберите HTML-шаблон:", template_files)
        selected_template = template_files[template_index]

        invoices = load_data_file(selected_data_file)
        invoice_ids = get_invoice_ids(invoices)

        if not invoice_ids:
            print_error("В файле не найден invoice_id")
            return 1

        invoice_index = choose_from_list("Выберите invoice_id:", invoice_ids)
        selected_invoice_id = invoice_ids[invoice_index]

        invoice = get_invoice_by_id(invoices, selected_invoice_id)
        if invoice is None:
            print_error("Выбранный invoice_id не найден")
            return 1

        validate_invoice_data(invoice)

        html_content = render_template(selected_template, invoice)

        output_filename = f"invoice_{selected_invoice_id}.pdf"
        output_path = OUTPUT_DIR / output_filename
        base_url = PROJECT_ROOT.as_uri() + "/"

        generate_pdf(html_content, output_path, base_url)

        print_success(f"PDF создан: {output_path.relative_to(PROJECT_ROOT)}")

        try:
            open_file(output_path)
            print_success("PDF открыт в программе по умолчанию")
        except RuntimeError as exc:
            print_error(str(exc))

        return 0

    except FileNotFoundError as exc:
        print_error(str(exc))
        return 1
    except ValueError as exc:
        print_error(str(exc))
        return 1
    except RuntimeError as exc:
        print_error(str(exc))
        return 1
    except KeyboardInterrupt:
        print()
        print_error("Операция отменена пользователем")
        return 130


if __name__ == "__main__":
    sys.exit(main())

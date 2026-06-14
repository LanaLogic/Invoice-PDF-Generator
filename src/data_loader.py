"""Загрузка и нормализация данных счетов из CSV и JSON."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd


def get_data_files(data_dir: Path) -> list[Path]:
    """Возвращает список CSV и JSON файлов в указанной директории."""
    extensions = {".csv", ".json"}
    files = sorted(
        f for f in data_dir.iterdir()
        if f.is_file() and f.suffix.lower() in extensions
    )
    return files


def load_csv(file_path: Path) -> list[dict[str, Any]]:
    """Читает CSV-файл и возвращает список строк как словарей."""
    try:
        df = pd.read_csv(file_path, encoding="utf-8")
        return df.to_dict(orient="records")
    except Exception as exc:
        raise ValueError("Не удалось прочитать CSV") from exc


def load_json(file_path: Path) -> list[dict[str, Any]]:
    """Читает JSON-файл и возвращает список счетов."""
    try:
        with file_path.open(encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, list):
            raise ValueError("JSON должен содержать массив счетов")
        return data
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("Не удалось прочитать JSON") from exc


def load_data_file(file_path: Path) -> list[dict[str, Any]]:
    """Загружает файл данных в зависимости от расширения."""
    suffix = file_path.suffix.lower()
    if suffix == ".csv":
        rows = load_csv(file_path)
        return normalize_csv_data(rows)
    if suffix == ".json":
        data = load_json(file_path)
        return normalize_json_data(data)
    raise ValueError(f"Неподдерживаемый формат файла: {suffix}")


def _build_item(product: str, qty: Any, price: Any) -> dict[str, Any]:
    """Формирует позицию счёта с рассчитанной суммой."""
    qty_num = float(qty)
    price_num = float(price)
    amount = qty_num * price_num
    return {
        "product": str(product),
        "qty": qty_num,
        "price": price_num,
        "amount": amount,
    }


def normalize_csv_data(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Преобразует плоские строки CSV в список счетов с позициями."""
    invoices_map: dict[str, dict[str, Any]] = {}

    for row in rows:
        invoice_id = str(row.get("invoice_id", "")).strip()
        if not invoice_id:
            continue

        if invoice_id not in invoices_map:
            invoices_map[invoice_id] = {
                "invoice_id": invoice_id,
                "company": str(row.get("company", "")),
                "client": str(row.get("client", "")),
                "date": str(row.get("date", "")),
                "items": [],
            }

        item = _build_item(
            row.get("product", ""),
            row.get("qty", 0),
            row.get("price", 0),
        )
        invoices_map[invoice_id]["items"].append(item)

    invoices = list(invoices_map.values())
    for invoice in invoices:
        invoice["total"] = sum(item["amount"] for item in invoice["items"])

    return invoices


def normalize_json_data(data: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Приводит JSON-счета к единой структуре с полем amount и total."""
    invoices: list[dict[str, Any]] = []

    for entry in data:
        items = [
            _build_item(
                item.get("product", ""),
                item.get("qty", 0),
                item.get("price", 0),
            )
            for item in entry.get("items", [])
        ]
        invoice = {
            "invoice_id": str(entry.get("invoice_id", "")),
            "company": str(entry.get("company", "")),
            "client": str(entry.get("client", "")),
            "date": str(entry.get("date", "")),
            "items": items,
            "total": sum(item["amount"] for item in items),
        }
        invoices.append(invoice)

    return invoices


def get_invoice_ids(invoices: list[dict[str, Any]]) -> list[str]:
    """Возвращает уникальные идентификаторы счетов в порядке появления."""
    seen: set[str] = set()
    ids: list[str] = []
    for invoice in invoices:
        invoice_id = invoice.get("invoice_id", "")
        if invoice_id and invoice_id not in seen:
            seen.add(invoice_id)
            ids.append(invoice_id)
    return ids


def get_invoice_by_id(
    invoices: list[dict[str, Any]],
    invoice_id: str,
) -> dict[str, Any] | None:
    """Возвращает счёт по идентификатору или None, если не найден."""
    for invoice in invoices:
        if invoice.get("invoice_id") == invoice_id:
            return invoice
    return None

"""Автоматическое открытие файлов в системе по умолчанию."""

from __future__ import annotations

import os
import platform
import subprocess
from pathlib import Path


def open_file(file_path: Path) -> None:
    """Открывает файл в приложении по умолчанию для текущей ОС."""
    path_str = str(file_path.resolve())
    system = platform.system()

    try:
        if system == "Windows":
            os.startfile(path_str)  # type: ignore[attr-defined]
        elif system == "Darwin":
            subprocess.run(["open", path_str], check=True)
        else:
            subprocess.run(["xdg-open", path_str], check=True)
    except Exception as exc:
        raise RuntimeError("Не удалось открыть PDF автоматически") from exc

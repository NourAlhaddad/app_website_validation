"""Reporting helpers."""

from __future__ import annotations

from pathlib import Path

from config.settings import REPORT_PATH


def ensure_report_directory() -> None:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

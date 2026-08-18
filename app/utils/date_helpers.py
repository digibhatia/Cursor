"""
date_helpers.py  —  editable
ISO date formatting helpers. Safe to modify during exercises.
"""
from datetime import date, datetime


def format_iso_date(value: date | datetime) -> str:
    """Format a date or datetime as an ISO-8601 date string (YYYY-MM-DD)."""
    return value.strftime("%Y-%m-%d")

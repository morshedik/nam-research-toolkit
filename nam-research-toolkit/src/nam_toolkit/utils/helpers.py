"""Helper utilities for NAM research toolkit."""

import re
from typing import Optional


def validate_email(email: str) -> bool:
    """
    Validate email address format.

    Args:
        email: Email address to validate

    Returns:
        True if valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def format_pmid(pmid: str) -> str:
    """
    Format PMID consistently.

    Args:
        pmid: PubMed ID

    Returns:
        Formatted PMID
    """
    return str(pmid).strip()


def sanitize_filename(filename: str, replacement: str = "_") -> str:
    """
    Sanitize filename by removing invalid characters.

    Args:
        filename: Original filename
        replacement: Character to replace invalid chars

    Returns:
        Sanitized filename
    """
    # Remove invalid characters
    invalid_chars = r'[<>:"/\\|?*\x00-\x1f]'
    sanitized = re.sub(invalid_chars, replacement, filename)

    # Remove leading/trailing spaces and dots
    sanitized = sanitized.strip('. ')

    # Limit length
    max_length = 255
    if len(sanitized) > max_length:
        sanitized = sanitized[:max_length]

    return sanitized


def parse_year_range(year_range: str) -> tuple:
    """
    Parse year range string.

    Args:
        year_range: Year range (e.g., "2020-2024")

    Returns:
        Tuple of (start_year, end_year)
    """
    parts = year_range.split("-")
    if len(parts) != 2:
        raise ValueError("Year range must be in format 'YYYY-YYYY'")

    start_year = int(parts[0].strip())
    end_year = int(parts[1].strip())

    if start_year > end_year:
        raise ValueError("Start year must be before end year")

    return start_year, end_year


def calculate_percentage(part: float, total: float, decimals: int = 2) -> float:
    """
    Calculate percentage safely.

    Args:
        part: Part value
        total: Total value
        decimals: Number of decimal places

    Returns:
        Percentage value
    """
    if total == 0:
        return 0.0

    percentage = (part / total) * 100
    return round(percentage, decimals)

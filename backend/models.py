"""
AURA BOUTIQUE - Data Models & Serialization Utilities
Helper classes and converters for JSON responses and database mappings.
"""

import json


def row_to_dict(row):
    """Converts a sqlite3.Row to a standard Python dictionary."""
    if row is None:
        return None
    d = dict(row)
    # Automatically deserialize JSON fields if detected
    for key in list(d.keys()):
        if key.endswith("_json") and isinstance(d[key], str):
            clean_key = key[:-5]  # remove '_json'
            try:
                d[clean_key] = json.loads(d[key])
            except Exception:
                d[clean_key] = d[key]
            del d[key]
    return d


def format_currency(amount):
    """Formats an amount into Indian Rupee string format."""
    try:
        val = int(amount)
        return f"₹{val:,}"
    except Exception:
        return f"₹{amount}"

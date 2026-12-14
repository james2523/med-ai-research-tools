"""Mask common direct identifiers in free text before sharing research notes.

This is a first-pass helper, not a substitute for institutional de-identification review.
"""
from __future__ import annotations
import re

_PATTERNS = [
    (re.compile(r"1[3-9]\d{9}"), "[PHONE]"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "[EMAIL]"),
    (re.compile(r"\b\d{17}[\dXx]\b"), "[ID]"),
    (re.compile(r"\b\d{4}[-/]\d{1,2}[-/]\d{1,2}\b"), "[DATE]"),
]

def mask_identifiers(text: str) -> str:
    result = text
    for pattern, replacement in _PATTERNS:
        result = pattern.sub(replacement, result)
    return result

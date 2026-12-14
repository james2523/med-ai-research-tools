"""Small, dependency-free utilities for medical research workflows."""
from .dedup import deduplicate_records, normalize_doi, normalize_title
from .deidentify import mask_identifiers
from .stats import describe, welch_t_test

__all__ = ["deduplicate_records", "normalize_doi", "normalize_title", "mask_identifiers", "describe", "welch_t_test"]
__version__ = "0.1.0"

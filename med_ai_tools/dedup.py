"""Deduplicate literature records exported from PubMed / Web of Science / CNKI."""
from __future__ import annotations
import re
from collections.abc import Iterable, Mapping

def normalize_doi(doi: str | None) -> str:
    if not doi:
        return ""
    value = doi.strip().lower()
    value = re.sub(r"^https?://(dx\.)?doi\.org/", "", value)
    return value.removeprefix("doi:").strip().rstrip(".")

def normalize_title(title: str | None) -> str:
    if not title:
        return ""
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", title.lower())

def deduplicate_records(records: Iterable[Mapping]) -> list[dict]:
    """Keep first occurrence; match on DOI first, then normalized title+year."""
    seen_doi, seen_title, kept = set(), set(), []
    for record in records:
        doi = normalize_doi(str(record.get("doi") or ""))
        title_key = (normalize_title(str(record.get("title") or "")), str(record.get("year") or ""))
        if doi and doi in seen_doi:
            continue
        if title_key[0] and title_key in seen_title:
            continue
        if doi:
            seen_doi.add(doi)
        if title_key[0]:
            seen_title.add(title_key)
        kept.append(dict(record))
    return kept

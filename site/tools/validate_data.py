#!/usr/bin/env python3
"""Offline structural and citation-integrity checks for Madaris data.json.

No network access is used. A clean result means the records are well-formed,
not that biographical claims, source quality, recording attribution, or rights
have been independently verified.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

DEFAULT_DATA = Path(__file__).resolve().parents[1] / "data.json"
CONFIDENCE = {"confirmed", "supported", "disputed"}
SECTIONS = {"identity", "biography", "career", "legacy", "style"}
LANGS = {"fa", "ar", "en"}
SOURCE_KEYS = {"id", "title", "publisher", "language", "date", "url", "type", "accessed", "credibility"}
CLAIM_KEYS = {"section", "fa", "ar", "en", "confidence", "source_ids"}
RECORDING_KEYS = {"title", "url", "duration", "publisher", "surah", "verses", "recitation", "event_place", "event_date", "authenticity", "rights", "catalogue_api", "rights_source", "provider_page"}


def _pairs_no_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def _is_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _valid_date(value: Any, nullable: bool = False) -> bool:
    if value is None:
        return nullable
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def _valid_url(value: Any, nullable: bool = False) -> bool:
    if value is None:
        return nullable
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
        return parsed.scheme in {"http", "https"} and bool(parsed.hostname) and parsed.username is None and parsed.password is None
    except ValueError:
        return False


def validate(data: Any) -> tuple[list[str], list[str]]:
    """Return (errors, warnings); warnings are non-blocking research gaps."""
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(data, list):
        return ["root: expected an array of reciter records"], warnings

    indices: dict[int, int] = {}
    names: dict[str, int] = {}
    for pos, row in enumerate(data, 1):
        where = f"row[{pos}]"
        if not isinstance(row, dict):
            errors.append(f"{where}: expected object")
            continue
        required = {"index", "name", "aliases", "claims", "sources", "recordings"}
        for key in sorted(required - row.keys()):
            errors.append(f"{where}: missing required field {key!r}")
        allowed_optional = {"same_person_as", "identity_note"}
        for key in row.keys() - required - allowed_optional:
            warnings.append(f"{where}: unfamiliar row field {key!r}; review schema drift")

        idx = row.get("index")
        if type(idx) is not int or idx < 1:
            errors.append(f"{where}.index: expected positive integer")
        elif idx in indices:
            errors.append(f"{where}.index: duplicate index {idx} (also row[{indices[idx]}])")
        else:
            indices[idx] = pos
        if "same_person_as" in row:
            related = row["same_person_as"]
            if type(related) is not int or related < 1 or related == idx:
                errors.append(f"{where}.same_person_as: expected another positive record index")
        if "identity_note" in row and not _is_text(row["identity_note"]):
            errors.append(f"{where}.identity_note: expected non-empty explanation")

        name = row.get("name")
        if not _is_text(name):
            errors.append(f"{where}.name: expected non-empty string")
        elif name in names:
            warnings.append(f"{where}.name: exact name also appears at row[{names[name]}]; review identity, do not auto-merge")
        else:
            names[name] = pos

        aliases = row.get("aliases")
        if not isinstance(aliases, list) or any(not _is_text(a) for a in aliases):
            errors.append(f"{where}.aliases: expected an array of non-empty strings")
        elif len(set(aliases)) != len(aliases):
            warnings.append(f"{where}.aliases: repeated alias; review without deleting source rows")

        sources = row.get("sources")
        local_ids: set[str] = set()
        if not isinstance(sources, list):
            errors.append(f"{where}.sources: expected array")
            sources = []
        for si, source in enumerate(sources, 1):
            sw = f"{where}.sources[{si}]"
            if not isinstance(source, dict):
                errors.append(f"{sw}: expected object")
                continue
            for key in sorted(SOURCE_KEYS - source.keys()):
                errors.append(f"{sw}: missing required field {key!r}")
            for key in source.keys() - SOURCE_KEYS:
                warnings.append(f"{sw}: unfamiliar source field {key!r}; review schema drift")
            sid = source.get("id")
            if not _is_text(sid):
                errors.append(f"{sw}.id: expected non-empty string")
            elif sid in local_ids:
                errors.append(f"{sw}.id: duplicate local source id {sid!r}")
            else:
                local_ids.add(sid)
            for key in ("title", "publisher", "language", "url", "type", "accessed", "credibility"):
                val = source.get(key)
                if not _is_text(val):
                    errors.append(f"{sw}.{key}: expected non-empty string")
            if source.get("language") not in LANGS:
                errors.append(f"{sw}.language: expected one of {', '.join(sorted(LANGS))}")
            if not _valid_date(source.get("date"), nullable=True):
                errors.append(f"{sw}.date: expected YYYY-MM-DD or null (unknown/unavailable)")
            if not _valid_date(source.get("accessed")):
                errors.append(f"{sw}.accessed: expected YYYY-MM-DD")
            if not _valid_url(source.get("url")):
                errors.append(f"{sw}.url: expected absolute HTTP(S) URL without embedded credentials")

        claims = row.get("claims")
        if not isinstance(claims, list):
            errors.append(f"{where}.claims: expected array")
            claims = []
        for ci, claim in enumerate(claims, 1):
            cw = f"{where}.claims[{ci}]"
            if not isinstance(claim, dict):
                errors.append(f"{cw}: expected object")
                continue
            for key in sorted(CLAIM_KEYS - claim.keys()):
                errors.append(f"{cw}: missing required field {key!r}")
            for key in claim.keys() - CLAIM_KEYS:
                warnings.append(f"{cw}: unfamiliar claim field {key!r}; review schema drift")
            for lang in ("fa", "ar", "en"):
                if not _is_text(claim.get(lang)):
                    errors.append(f"{cw}.{lang}: expected non-empty translated text")
            if claim.get("section") not in SECTIONS:
                errors.append(f"{cw}.section: unexpected section; expected one of {', '.join(sorted(SECTIONS))}")
            if claim.get("confidence") not in CONFIDENCE:
                errors.append(f"{cw}.confidence: expected one of {', '.join(sorted(CONFIDENCE))}")
            refs = claim.get("source_ids")
            if not isinstance(refs, list) or any(not _is_text(ref) for ref in refs):
                errors.append(f"{cw}.source_ids: expected array of non-empty source IDs")
            else:
                if not refs:
                    warnings.append(f"{cw}: no cited sources; keep claim unverified until supported")
                if len(set(refs)) != len(refs):
                    errors.append(f"{cw}.source_ids: duplicate source reference")
                for ref in refs:
                    if ref not in local_ids:
                        errors.append(f"{cw}.source_ids: {ref!r} does not resolve to a source in this record")

        if not claims:
            warnings.append(f"{where} (index {idx!r}): no claims; research is pending, not a negative finding")
        if not sources and claims:
            warnings.append(f"{where} (index {idx!r}): claims exist but no source records are listed")

        recordings = row.get("recordings")
        if not isinstance(recordings, list):
            errors.append(f"{where}.recordings: expected array")
            recordings = []
        for ri, recording in enumerate(recordings, 1):
            rw = f"{where}.recordings[{ri}]"
            if not isinstance(recording, dict):
                errors.append(f"{rw}: expected object")
                continue
            for key in sorted(RECORDING_KEYS - recording.keys()):
                errors.append(f"{rw}: missing required field {key!r}")
            for key in recording.keys() - RECORDING_KEYS:
                warnings.append(f"{rw}: unfamiliar recording field {key!r}; review schema drift")
            for key in ("title", "publisher", "verses", "recitation", "authenticity", "rights"):
                if not _is_text(recording.get(key)):
                    errors.append(f"{rw}.{key}: expected non-empty string")
            if recording.get("duration") is not None and not _is_text(recording.get("duration")):
                errors.append(f"{rw}.duration: expected non-empty string or null (unknown/unavailable)")
            for key in ("url", "catalogue_api", "rights_source", "provider_page"):
                if not _valid_url(recording.get(key), nullable=True):
                    errors.append(f"{rw}.{key}: expected absolute HTTP(S) URL or null")
            if type(recording.get("surah")) is not int or not 1 <= recording["surah"] <= 114:
                errors.append(f"{rw}.surah: expected integer from 1 to 114")
            for key in ("event_place", "event_date"):
                if recording.get(key) is not None and not _is_text(recording.get(key)):
                    errors.append(f"{rw}.{key}: expected non-empty string or null (unknown)")
            if recording.get("event_date") is not None and not _valid_date(recording.get("event_date")):
                errors.append(f"{rw}.event_date: expected YYYY-MM-DD or null")
    for pos, row in enumerate(data, 1):
        if isinstance(row, dict) and "same_person_as" in row:
            related = row["same_person_as"]
            if type(related) is int and related not in indices:
                errors.append(f"row[{pos}].same_person_as: target index {related} does not exist")
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", nargs="?", type=Path, default=DEFAULT_DATA, help="data.json (default: project site/data.json)")
    parser.add_argument("--strict", action="store_true", help="treat non-blocking research-gap warnings as failure")
    args = parser.parse_args(argv)
    try:
        with args.data.open(encoding="utf-8") as stream:
            data = json.load(stream, object_pairs_hook=_pairs_no_duplicates)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: cannot read valid JSON from {args.data}: {exc}", file=sys.stderr)
        return 2

    errors, warnings = validate(data)
    for issue in errors:
        print(f"ERROR: {issue}")
    for issue in warnings:
        print(f"WARN: {issue}")
    if not errors:
        print(f"OK: structural and citation checks passed for {len(data)} records; {len(warnings)} research-gap warning(s).")
    if errors or (args.strict and warnings):
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

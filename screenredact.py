"""screenredact — redact matching text before a capture is stored."""
from __future__ import annotations


def capture(regions: list[dict], rules: list[str]) -> dict:
    if not regions or not rules:
        raise ValueError("regions and rules required")
    cleaned_rules = []
    for rule in rules:
        if not rule.strip():
            raise ValueError("blank rule")
        cleaned_rules.append(rule)
    saved = []
    for region in regions:
        name = str(region.get("name", "")).strip()
        text = str(region.get("text", ""))
        if not name:
            raise ValueError("region name required")
        masked = text
        for rule in cleaned_rules:
            masked = masked.replace(rule, "[redacted]")
        saved.append({"name": name, "text": masked})
    for region in saved:
        for rule in cleaned_rules:
            if rule in region["text"]:
                raise RuntimeError("redaction failed")
    return {"stored_raw": False, "regions": saved}

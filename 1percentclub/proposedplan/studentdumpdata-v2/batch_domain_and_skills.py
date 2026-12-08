"""INI domain lookup + skill label from batch_name (Masai Jordans v1)."""
from __future__ import annotations

import json
import re
from pathlib import Path

DIR = Path(__file__).resolve().parent
INI_MAP_PATH = DIR / "ini_batch_domain_map.json"

# Manual overrides not yet on INI sheet (cohort-specific).
DOMAIN_OVERRIDES: dict[str, str] = {
    "BITSoM-FTAI-2601": "Business",
    "BITSoM-PM-2601": "Business",
    "IITP-PM-2512": "Business",
    "IITR-PM-2510": "Business",
}


def load_batch_to_domain() -> dict[str, str]:
    with open(INI_MAP_PATH, encoding="utf-8") as f:
        data = json.load(f)
    out = dict(data.get("batch_to_domain", {}))
    out.update(DOMAIN_OVERRIDES)
    return out


def infer_skill(batch_name: str) -> str | None:
    """Return skill label from batch token rules (first match wins)."""
    b = batch_name.upper().replace(" ", "")

    if "FTAI" in b:
        return "Fintech"
    if "SDAI" in b:
        return "Software (Web)"
    if re.search(r"(?<![A-Z])SE(?![A-Z])", b) or "-SE-" in b:
        return "Software (Web)"
    if "AIML" in b or "DSAIML" in b:
        return "AIML"
    if "PMGM" in b or re.search(r"-PM-", b) or re.search(r"-PM(?=\d|$)", b):
        return "Product Management"
    if re.search(r"-DM-", b) or "DMAI" in b or re.search(r"-DM(?=\d|$)", b):
        return "Digital Marketing"
    if re.search(r"-BA-", b) or re.search(r"-BA(?=\d|$)", b) or "BAAI" in b:
        return "Business Analytics"
    if "AAIT" in b or re.search(r"AAI", b):
        return "Data Analytics"
    if re.search(r"-DA-", b) or re.search(r"-DA(?=\d|$)", b) or b.startswith("WE-DA"):
        return "Data Analytics"
    if re.search(r"-AS-", b) or re.search(r"-AS(?=\d|$)", b):
        return "Agentic Systems"
    return None
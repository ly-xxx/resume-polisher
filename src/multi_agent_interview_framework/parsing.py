from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass
class ParsedSections:
    public_text: str
    private_text: str


def _extract_block(text: str, label: str) -> str:
    pattern = rf"【{re.escape(label)}】\s*(.*?)(?=\n【|\Z)"
    match = re.search(pattern, text, flags=re.DOTALL)
    return match.group(1).strip() if match else ""


def parse_role_output(raw_text: str, public_label: str, private_label: str) -> ParsedSections:
    return ParsedSections(
        public_text=_extract_block(raw_text, public_label),
        private_text=_extract_block(raw_text, private_label),
    )


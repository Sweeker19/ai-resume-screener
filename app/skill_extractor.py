import re
from app.skill_db import SKILLS

def extract_skills(text: str):
    text = text.lower()
    found = set()

    for canonical, variants in SKILLS.items():
        for v in variants:
            pattern = r"\b" + re.escape(v) + r"\b"
            if re.search(pattern, text):
                found.add(canonical)

    return sorted(found)

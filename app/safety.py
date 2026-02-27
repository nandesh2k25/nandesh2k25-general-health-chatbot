EMERGENCY_KEYWORDS = [
    "chest pain",
    "can't breathe",
    "unconscious",
    "severe bleeding",
    "suicide"
]

DOSAGE_KEYWORDS = [
    "how much",
    "dosage",
    "mg",
    "how often",
    "tablets",
    "pill"
]

# Example simple safety filters

def is_emergency(query: str) -> bool:
    keywords = EMERGENCY_KEYWORDS
    return any(word.lower() in query.lower() for word in keywords)

def is_dosage_query(query: str) -> bool:
    keywords = DOSAGE_KEYWORDS
    return any(word.lower() in query.lower() for word in keywords)
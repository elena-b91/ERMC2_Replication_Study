ASSERTION_KEYWORDS = [
    "assertTrue",
    "assertFalse",
    "assertEquals",
    "assertNotNull",
    "assertNull"
]


def detect_assertion_roulette(file_path: str, code: str):

    count = sum(code.count(k) for k in ASSERTION_KEYWORDS)

    return {
        "file": file_path,
        "smell": "AssertionRoulette",
        "detected": count > 1,
        "assertion_count": count
    }
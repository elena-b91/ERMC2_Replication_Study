from .parser import parse_code

def detect_sensitive_equality(code: str):

    tree = parse_code(code)
    text = code

    # heuristic: string comparisons using equals
    has_equals = ".equals(" in text
    has_assert_equals = "assertEquals" in text

    return {
        "smell": "SensitiveEquality",
        "detected": has_equals or has_assert_equals
    }
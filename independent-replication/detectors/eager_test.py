from .parser import parse_code

def detect_eager_test(code: str):

    # heuristic: multiple method calls in one test
    calls = code.count("test") + code.count("assert")

    return {
        "smell": "EagerTest",
        "detected": calls > 10
    }
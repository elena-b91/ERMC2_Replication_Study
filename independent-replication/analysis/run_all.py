import pandas as pd
from analysis.dataset_loader import load_java_tests
from detectors.assertion_roulette import detect_assertion_roulette
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
DATASET = BASE_DIR.parent / "evosuite-tests"

print("DATASET EXISTS:", DATASET.exists())
print("DATASET PATH:", DATASET)

files = load_java_tests(DATASET)

rows = []

for f in files:

    code = f.read_text(errors="ignore")

    ar = detect_assertion_roulette(str(f), code)

    rows.append({
        "file": str(f),
        "AssertionRoulette": int(ar["detected"]),
        "SensitiveEquality": 0,
        "EagerTest": 0,
        "MysteryGuest": 0,
        "ResourceOptimism": 0,
        "IndirectTesting": 0
    })

df = pd.DataFrame(rows)

OUTPUT_DIR.mkdir(exist_ok=True)

df.to_csv(OUTPUT_DIR / "results.csv", index=False)

print("Done:", len(df))
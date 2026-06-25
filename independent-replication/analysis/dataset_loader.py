from pathlib import Path

def load_java_tests(root_dir):

    root = Path(root_dir)

    files = list(root.rglob("*_ESTest.java"))

    print("DEBUG root:", root)
    print("DEBUG total ESTest files found:", len(files))

    return files
import os

ENTRY_FILE = "excuse.txt"


def load_entry():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY_FILE)
    with open(path, encoding="utf-8") as f:
        return f.read().strip()


def main():
    text = load_entry()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
    print(text)
    return text


if __name__ == "__main__":
    main()

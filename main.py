import os

TEXT = "I'm not cold. The HOUSE is cold. Put on a hoodie before I turn the thermostat down to 64."
LIMIT = 160


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        return path
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        return path


def main():
    assert "\n" not in TEXT, "final text must be one line"
    assert len(TEXT) <= LIMIT, f"too long: {len(TEXT)} > {LIMIT}"
    path = write_entry(TEXT)
    print(TEXT)
    print(f"[{len(TEXT)} chars -> {path}]")


if __name__ == "__main__":
    main()

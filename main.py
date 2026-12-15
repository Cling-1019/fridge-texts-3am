import os


def fridge_message():
    yield "u up?"
    yield "i have leftover noodles,"
    yield "a mysterious jar,"
    yield "and feelings i've kept cold since Tuesday."


def main():
    text = " ".join(fridge_message())
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()

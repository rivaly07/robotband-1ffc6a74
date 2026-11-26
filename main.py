import os

ENTRY = "The Rolling Codes - 'You Can't Always Get What You Cache'; their encore vanished in a factory reset."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
        output.write(ENTRY)


if __name__ == "__main__":
    main()

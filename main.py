import os

LINE = 'At 6:30 you unplugged me for your vape, said "one sec," now I\'m 4% watching you Groupon a hot tub—cut the blue wire, Susan.'


def validate(line):
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if len(line.split()) > 25:
        raise ValueError("entry must be 25 words or fewer")
    if not line.strip():
        raise ValueError("entry must not be blank")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()

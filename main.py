import os

LINE = 'I meant to stop, but you were waving with the same hand holding your coffee and I genuinely thought you were just excited to see me.'


def main():
    for directory in ("/output", "."):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()

import os

LINE = (
    "Over the next 12 months, AI stocks will outrun Bitcoin: they tax every "
    "model, chip and watt, while Bitcoin mints no cash and needs a richer "
    "believer to rise."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

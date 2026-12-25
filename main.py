from pathlib import Path


LINE = "Ho ho, sorry about the wrong gift! The reindeer sorted by smell, so I gave you the cheese and your bicycle went to a mouse."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

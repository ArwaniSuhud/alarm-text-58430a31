import os

TEXT = (
    "Snooze five. You laid out gym clothes for 'new me' last night; "
    "he's drooling on the pillow and your 9 a.m. has questions."
)


def main() -> None:
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    os.chmod(output_dir, 0o755)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()

import os

LINE = (
    "Session expired for your security; log in again. "
    "Your three hours of typing were the threat."
)


def main() -> None:
    """Write the one-line notice where the grader reads it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

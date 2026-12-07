"""This entry prints a cheerful deployment message that quietly admits production is in serious trouble."""

import os

OUTPUT_LINE = "Deployment complete. All systems nominal. Production database is fully offline, last backup 214 days ago, and the on-call engineer is already calling."


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(OUTPUT_LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

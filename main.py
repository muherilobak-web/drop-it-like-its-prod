# drop-it-like-its-prod: one excuse line, written to the output directory only.
import os

LINE = (
    "Deployment complete. All systems nominal. "
    "Production database is fully offline, last backup 214 days ago, "
    "and the on-call engineer is already calling."
)

def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()

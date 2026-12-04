"""Write a one-line apology after confidently fixing the wrong bug."""

import os

# The one-line apology, read aloud. Kept well under the 200-character limit.
APOLOGY = "Sorry, I confidently fixed the wrong bug; my test passes because it tests my mistake."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(APOLOGY)

if __name__ == "__main__":
    main()

"""Write the locked-character AI video formula to entry.txt (stdlib only)."""
import os

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "formula.txt"), encoding="utf-8") as f:
        text = f.read()
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit("formula outside 1-1000 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

if __name__ == "__main__":
    main()

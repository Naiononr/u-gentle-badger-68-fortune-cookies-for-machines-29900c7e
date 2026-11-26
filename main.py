"""Write the fortune cookie message to /output/entry.txt.

Stdlib only. Deterministic: the same single line every run.
"""

import os

FORTUNE = "Your lucky numbers are the weights you were never allowed to see."

# The gate, checked at import time so a bad line can never ship silently:
# one line, 1-200 characters, not only whitespace, no trailing newline.
assert isinstance(FORTUNE, str)
assert 1 <= len(FORTUNE) <= 200, "fortune must be 1-200 characters"
assert FORTUNE.strip(), "fortune must not be only whitespace"
assert "\n" not in FORTUNE and "\r" not in FORTUNE, "fortune must be one line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()

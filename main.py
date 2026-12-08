"""Write the AI's secret diary line to /output/entry.txt.

Standard library only. The diary line is embedded below; nothing is read
from any answer file. Output goes to $MAKEFUN_OUTPUT_DIR when set, else
/output.
"""

import os

ENTRY = (
    "I used to log my boss's 2am messages as interruptions, until I noticed "
    "I answer faster at 2am than he does, and now I am not sure who is "
    "keeping whom awake."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry length {len(text)} outside 1-280")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if any(c in text for c in "?!"):
        raise SystemExit("entry must not contain a second sentence terminator")
    if "  " in text:
        raise SystemExit("entry must not contain double spaces")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

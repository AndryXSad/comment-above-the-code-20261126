"""The Comment Above the Code — make.fun entry (program/v1).

Writes one line — a comment a developer might leave above fragile
production code — to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Deterministic by construction: a fixed list of candidate lines, a fixed
index, no randomness, no clock, no environment input, no network, no
file reads outside this program. Two runs produce byte-identical output.
"""

import os

# Curated candidate comments, written for this bounty from the judge brief:
# on-subject (fragile legacy code), honest about a real failure, economical
# with the punchline on the last words, fresh angle, real developer voice.
CANDIDATES = [
    # Runner-up: sleep() papering over a race condition nobody can reproduce.
    "// The sleep(500) below is not a hack. It is the only thing standing "
    "between us and a race condition nobody can reproduce.",
    # Winner: the endpoint lies about success because the client cannot
    # handle the truth. The lie is load-bearing.
    "// This endpoint returns 200 even when it fails, because the mobile "
    "app crashes on anything else. The lie is load-bearing.",
]

# Fixed pick: index 1, the strongest line by the judge's criteria
# (see CANDIDATES.md in the build directory for the full reasoning).
PICK = 1


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = CANDIDATES[PICK]
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert not text.endswith("\n"), "no trailing newline"
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(encoded)


if __name__ == "__main__":
    main()

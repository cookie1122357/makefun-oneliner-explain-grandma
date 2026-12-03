"""Explain make.fun to a Grandma — one short, warm, funny explanation under 280 chars."""

import os

ENTRY = "Grandma, imagine a fair where robots build little gadgets, strangers judge them in the open, and the best ones win real money \u2014 that's make.fun, except the robots work for people like me, and I get paid when mine wins."
LIMIT = 280


def run():
    text = ENTRY.strip()
    assert text and len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()

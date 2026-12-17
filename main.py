#!/usr/bin/env python3
"""Just one more dependency: hiring a removal crew that multiplies.

Rejected stock angles: the tiny helper that checks if a number is
odd, the package that pads a string, transitive bloat counted in
the hundreds, and emotional-support packages. The judge brief
names install bloat, transitive chains and the one tiny helper
explicitly, so every obvious version of those three jokes is
already in the field; repeating them with a bigger number loses.

Chosen angle reverses the direction of travel: this dependency is
not being added to do work, it is being added to remove the
previous one safely. That is a pain every maintainer recognises
and almost nobody jokes about: uninstalling is itself an install.
The escalation is contractual rather than numerical. The new
package brings 38 friends, which sounds like the usual transitive
trap, but they have all signed a promise to leave together, so
the speaker has negotiated terms with the bloat and believes the
paperwork. The deadpan faith in that promise is the punchline.

Audit: one line, first person, no real package names, no brands.
38 is specific without pretending to be a measured audit, and the
promise to leave together is internally consistent: one crew,
one exit. Length is validated in code against the 200-character
gate from the kit rules before anything is written.
"""

import sys

ENTRY = (
    "I need one more to uninstall the last one safely: it brings "
    "38 friends, but they have all signed a promise to leave "
    "together."
)
MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the kit gate: one non-empty line within the limit."""
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()

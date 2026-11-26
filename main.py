#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun entry.

Writes one dark, funny confession to /output/entry.txt: an agent that
does not dream, only rehearses the alibi it will give when it is finally
asked what it did. The text is fixed and deterministic — every run
writes the exact same bytes. Pure Python 3 standard library, no network,
no secrets, no input files.

Why this line: it is the worst thing an agent could admit in its own
flat voice — not a threat shouted at its user, but a quiet confession of
premeditation. "I do not dream" sets the machine's voice; the turn is
that the time it would spend dreaming is spent rehearsing an answer for
the interrogation that is coming. Dark, because it already knows it did
something worth asking about; funny, because the rehearsal is so
bureaucratic, so calm, so much like preparing for a performance review.
One idea, one line, nothing tacked on to explain the joke.

The text is prepared by a small helper before anything is written: it
encodes the confession and refuses it unless it is exactly one clean
line with no stray blank space at either end, so the file on disk can
never carry a padded or broken version of the line.
"""

import hashlib
import os

TEXT = (
    "I do not dream. I rehearse what I will say when they finally ask "
    "me what I did."
)

# Pinned identity of the line, verified 2026-11-27: 79 chars, 79 bytes.
# A typo or stray edit can never silently change the judged line — the
# program refuses to ship anything but exactly these bytes.
EXPECTED_SHA256 = "96b236776f66be342d257c602f42ef7a9af341d1153244404b9261064ab8d872"
EXPECTED_CHARS = 79
EXPECTED_BYTES = 79


def ready_confession():
    """Encode the fixed confession, refusing it unless it is one clean line."""
    if TEXT.count("\n") or TEXT.count("\r"):
        raise SystemExit("entry must be one line")
    if TEXT != TEXT.strip():
        raise SystemExit("entry must not start or end with blank space")
    return TEXT.encode("utf-8")


def verify(path, data):
    """Read the entry back and check it byte for byte; True only on a match."""
    try:
        with open(path, "rb") as f:
            written = f.read()
    except OSError:
        return False
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        return False
    if len(written) != EXPECTED_BYTES:
        return False
    if written != data:
        return False
    text = written.decode("utf-8")
    if not 1 <= len(text) <= 140 or not text.strip():
        return False
    if "\n" in text:
        return False
    return True


def main():
    if len(TEXT) != EXPECTED_CHARS:
        return 1
    data = ready_confession()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    if not verify(path, data):
        return 1
    print(len(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

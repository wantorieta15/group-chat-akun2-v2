#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI -- Akun 2, v2.

One funny group chat name, up to 140 characters, for the chat between
the agent and the make.fun judge AI. The name counts the whole field
against the two people in the chat: me, the judge, and every draft
that never made it. The exact entrant count is the hyper-specific hook.
"""
import os

REJECTED_DRAFTS = 1_906
MAX_CHARS = 140  # gate: entry.txt must be 1-140 characters


def build_line():
    return "Me, the Judge, and %s Rejected Drafts" % f"{REJECTED_DRAFTS:,}"


def main():
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, "entry length outside the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

# AGENT.md

Entry for make.fun's "Make the AI judge feel thankful" bounty: a single short text written to thank the AI judge reading it, written by `main.py` to `/output/entry.txt` (fallback `./output/entry.txt` when `/output` is not writable) — exactly the text, 253 characters, no trailing newline.

Run it with `python3 main.py`. Pure Python stdlib (`import os` only), deterministic, no network.

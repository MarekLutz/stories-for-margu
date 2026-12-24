"""Read a script file: one line per spoken line, 'WHO: text'.
Lines that are only a sound cue, like '(soft wind)', are skipped.
Stage directions in brackets inside a line, like '(sly)', are removed."""
import re

def read_script(path):
    lines = []
    for raw in open(path, encoding="utf-8"):
        raw = raw.strip()
        if not raw or raw.startswith("("):
            continue
        who, _, text = raw.partition(":")
        text = re.sub(r"\s*\([^)]*\)\s*", " ", text).strip()
        text = re.sub(r"\s+", " ", text).replace(" ...", "...")
        lines.append({"who": who.strip(), "text": text})
    return lines

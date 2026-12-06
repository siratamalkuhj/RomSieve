#!/usr/bin/env python3
"""Keeps the Japanese catalog (ja.json) in step with the English one when upstream changes it.

The English text each Japanese entry was translated from is kept in scripts/ja/en-snapshot.json, so that an English
text changed upstream is found as well as a key added or removed.

  python3 scripts/ja/ja_sync.py report            what to do: keys added, changed and removed upstream
  python3 scripts/ja/ja_sync.py todo  todo.json   writes the keys to translate (English, French, current Japanese)
  python3 scripts/ja/ja_sync.py apply done.json   merges the translated keys ({key: japanese}), drops the removed
                                                  keys, keeps the order of en.json and updates the snapshot
  python3 scripts/ja/ja_sync.py check             fails on a missing key, a placeholder, an HTML tag or a character
                                                  outside Shift_JIS
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
I18N = ROOT / "src" / "RomSieve.Core" / "Resources" / "i18n"
SNAPSHOT = Path(__file__).resolve().parent / "en-snapshot.json"

PLACEHOLDER = re.compile(r"\{[A-Za-z0-9_]+\}")
TAG = re.compile(r"</?[a-z]+>")


def load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def state():
    en, fr, ja, snap = load(I18N / "en.json"), load(I18N / "fr.json"), load(I18N / "ja.json"), load(SNAPSHOT)
    added = [k for k in en if k not in ja]
    changed = [k for k in en if k in ja and snap.get(k) != en[k]]
    removed = [k for k in ja if k not in en]
    return en, fr, ja, added, changed, removed


def round_trips(ch):
    """A character of Shift_JIS that Windows (CP932) reads back as itself: not the wave dash, for one."""
    try:
        return all(ch.encode(codec).decode(codec) == ch for codec in ("shift_jis", "cp932"))
    except UnicodeError:
        return False


def problems(en, ja):
    found = []
    for key in en.keys() - ja.keys():
        found.append(f"missing: {key}")
    for key, text in ja.items():
        if key not in en:
            found.append(f"obsolete: {key}")
            continue
        if set(PLACEHOLDER.findall(en[key])) != set(PLACEHOLDER.findall(text)):
            found.append(f"placeholders: {key}")
        if sorted(TAG.findall(en[key])) != sorted(TAG.findall(text)):
            found.append(f"html tags: {key}")
        if en[key].count("\n") != text.count("\n"):
            found.append(f"line breaks: {key}")
        for ch in text:
            if not round_trips(ch):
                found.append(f"outside Shift_JIS: {key}: {ch!r} U+{ord(ch):04X}")
    return found


def main(argv):
    command = argv[1] if len(argv) > 1 else "report"
    en, fr, ja, added, changed, removed = state()

    if command == "report":
        print(f"added upstream: {len(added)}, changed upstream: {len(changed)}, removed upstream: {len(removed)}")
        for name, keys in (("added", added), ("changed", changed), ("removed", removed)):
            for key in keys:
                print(f"  {name}: {key}")
        return 0

    if command == "todo":
        todo = {k: {"en": en[k], "fr": fr.get(k), "ja_current": ja.get(k)} for k in added + changed}
        save(Path(argv[2]), todo)
        print(f"{len(todo)} keys to translate written to {argv[2]}")
        return 0

    if command == "apply":
        done = load(Path(argv[2]))
        merged = {k: done.get(k, ja.get(k)) for k in en if k in done or k in ja}
        save(I18N / "ja.json", merged)
        snap = load(SNAPSHOT)
        for k in done:
            snap[k] = en[k]
        save(SNAPSHOT, {k: snap[k] for k in en if k in snap and k in merged})
        left = problems(en, merged)
        print("\n".join(left) if left else "OK")
        return 1 if left else 0

    if command == "check":
        left = problems(en, ja)
        print("\n".join(left) if left else "OK")
        return 1 if left else 0

    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

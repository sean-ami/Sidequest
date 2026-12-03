#!/usr/bin/env python3
"""Write audio/overrides.json (exact line cuts) from ElevenLabs word timestamps.

  python3 overrides_from_words.py <project> <words.json>

words.json: the "words" list from creative_get_flow_run_status for the chosen take,
e.g. [{"text": "Sharks", "start": 0, "end": 0.48}, ...]. Lines are matched by counting
whitespace-separated words of each line's "spoken" text in script.json (one take: T01_all).
"""
import json, sys, pathlib

proj, words_file = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
script = json.loads((proj / "script.json").read_text())
words = [w for w in json.loads(words_file.read_text()) if w.get("type", "word") == "word"]
lines = [l for t in script["takes"] for l in t["lines"]]
cuts, i = {}, 0
for n, line in enumerate(lines):
    if n > 0:
        cuts[str(line["id"])] = round(max(0.0, words[i]["start"] - 0.04), 3)
    i += len(line["spoken"].split())
if i != len(words):
    print(f"warning: script has {i} words, the voice has {len(words)}; check the cuts by ear", file=sys.stderr)
(proj / "audio").mkdir(exist_ok=True)
(proj / "audio" / "overrides.json").write_text(json.dumps({"cut_before": cuts}, indent=1))
print("cut_before:", cuts)

#!/usr/bin/env python3
"""Probe 8 stills across the film (first and last frame included) into out/contact.png.
  python3 contact.py <project>      (run with the venv python)"""
import json, pathlib, subprocess, sys, os
from PIL import Image

proj = pathlib.Path(sys.argv[1]).resolve()
eng = pathlib.Path(os.environ.get("FACT_SHORT_HOME", pathlib.Path.home() / ".cache/fact-short")) / "engine/skills/cinematic-film/scripts"
d = json.loads((proj / "audio/timing.json").read_text())["total_duration"]
ts = [0.02] + [round(d * f, 2) for f in (0.15, 0.3, 0.45, 0.58, 0.7, 0.82)] + [round(d - 0.03, 2)]
subprocess.run([sys.executable, "-I", str(eng / "render.py"), "--project", str(proj), "--size", "540x960",
                "--probe", ",".join(f"{t:.2f}" for t in ts)], check=True, cwd=proj, capture_output=True)
ims = [Image.open(proj / f"out/probe/t{t:07.2f}.png").resize((270, 480)) for t in ts]
sheet = Image.new("RGB", (270 * 4 + 30, 480 * 2 + 10), (255, 255, 255))
for i, im in enumerate(ims):
    sheet.paste(im, ((i % 4) * 280, (i // 4) * 490))
sheet.save(proj / "out/contact.png")
print(proj / "out/contact.png", "(first and last stills must match for the loop)")

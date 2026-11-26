#!/usr/bin/env python3
"""Blur private regions (names, IPs, paths, emails) in product screenshots.

usage: redact.py shot.jpg out.jpg scale "x,y,w,h" ["x,y,w,h" ...]
Rects are in the coordinates you measured on a preview; scale converts them to
the file's pixels (2 for a 2x retina capture measured at 1x). Keep the original
file; write the redacted copy to the path the composition uses.
Tip: measure rects on a gridded preview:
  ffmpeg -i shot.jpg -vf "scale=1440:-1,drawgrid=w=100:h=100:t=1:c=blue@0.5" grid.jpg
"""
import subprocess, sys

src, out, scale = sys.argv[1], sys.argv[2], float(sys.argv[3])
rects = [[round(float(v) * scale) for v in r.split(",")] for r in sys.argv[4:]]
parts = [f"[0:v]crop={w}:{h}:{x}:{y},boxblur=22:4[b{i}]" for i, (x, y, w, h) in enumerate(rects)]
chain, cur = ";".join(parts), "[0:v]"
for i, (x, y, w, h) in enumerate(rects):
    chain += f";{cur}[b{i}]overlay={x}:{y}[o{i}]"; cur = f"[o{i}]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-filter_complex", chain,
                "-map", cur, "-q:v", "2", out], check=True)
print("redacted", len(rects), "regions ->", out)

#!/usr/bin/env python3
"""Generate compositions/carry.html: one connected transition per cut.

Each transition: a glowing dot appears on the outgoing scene's focal element,
swells into a full-frame circle that covers the cut, then shrinks into the
incoming scene's focal element and leaves an echo ring there.

usage: make_carry.py cuts.json compositions/carry.html [accent=#e8231a]
cuts.json: [{"t": 11.18, "from": [1100, 495], "to": [640, 590]}, ...]
  t    = cut time on the root timeline (snap it to a music beat)
  from = focal point (px) in the outgoing scene, to = focal point in the incoming one
Mount carry.html on the root over every scene (z-index above scenes, below any HUD),
data-start 0 and data-duration = film length.
"""
import json, sys

cuts = json.load(open(sys.argv[1])); out = sys.argv[2]
accent = sys.argv[3] if len(sys.argv) > 3 else "#e8231a"
R = 2400
els, tw = [], []
for i, c in enumerate(cuts):
    T, (ax, ay), (bx, by) = c["t"], c["from"], c["to"]
    r = lambda x: round(x, 3)
    els += [f'    <div id="cd-{i}" class="cdot" style="left:{ax-16}px;top:{ay-16}px"></div>',
            f'    <div id="cf-{i}" class="cfill"></div>',
            f'    <div id="cr-{i}" class="cring" style="left:{bx-60}px;top:{by-60}px"></div>']
    tw += [
        f'    tl.fromTo("#cd-{i}", {{ scale: 0, opacity: 1 }}, {{ scale: 1.3, duration: 0.18, ease: "back.out(3)", immediateRender: false }}, {r(T-0.68)});',
        f'    tl.to("#cd-{i}", {{ scale: 1, duration: 0.12, ease: "sine.inOut" }}, {r(T-0.5)});',
        f'    tl.set("#cd-{i}", {{ opacity: 0 }}, {r(T-0.36)});',
        f'    tl.set("#cf-{i}", {{ opacity: 1 }}, {r(T-0.39)});',
        f'    tl.fromTo("#cf-{i}", {{ clipPath: "circle(16px at {ax}px {ay}px)" }}, {{ clipPath: "circle({R}px at {ax}px {ay}px)", duration: 0.4, ease: "power2.in", immediateRender: false }}, {r(T-0.4)});',
        f'    tl.set("#cf-{i}", {{ clipPath: "circle({R}px at {bx}px {by}px)" }}, {r(T)});',
        f'    tl.to("#cf-{i}", {{ clipPath: "circle(0px at {bx}px {by}px)", duration: 0.6, ease: "power3.out" }}, {r(T+0.001)});',
        f'    tl.set("#cf-{i}", {{ opacity: 0 }}, {r(T+0.62)});',
        f'    tl.fromTo("#cr-{i}", {{ scale: 0.2, opacity: 0 }}, {{ scale: 1, opacity: 0.9, duration: 0.12, immediateRender: false }}, {r(T+0.42)});',
        f'    tl.to("#cr-{i}", {{ scale: 3.2, opacity: 0, duration: 0.7, ease: "power2.out" }}, {r(T+0.54)});',
    ]
html = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cfill {{ position: absolute; inset: 0; opacity: 0; background: radial-gradient(circle at 50% 50%, {accent} 0%, {accent} 55%, #000 160%); }}
    .cdot {{ position: absolute; width: 32px; height: 32px; border-radius: 50%; background: {accent}; box-shadow: 0 0 30px 10px {accent}; opacity: 0; }}
    .cring {{ position: absolute; width: 120px; height: 120px; border-radius: 50%; border: 3px solid {accent}; opacity: 0; }}
  </style>
  <div id="root" data-composition-id="carry" data-width="1920" data-height="1080" data-layout-ignore>
{chr(10).join(els)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tw)}
    window.__timelines["carry"] = tl;
  </script>
</template>
'''
open(out, "w").write(html)
print(len(cuts), "transitions ->", out)

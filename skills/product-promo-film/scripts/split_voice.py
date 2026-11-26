#!/usr/bin/env python3
"""Split one grouped TTS take into its lines at the pauses.

Use when the TTS provider is rate-limited per request: send several script lines
in one request (joined with blank lines, style asks for a one-second pause between
lines), then cut the take back into lines here.

usage: split_voice.py take.wav out_dir prefix start_index "line one" "line two" ...
Writes out_dir/<prefix><NN>.wav (silence-trimmed) and prints each duration.
Cuts land on the longest quiet run within 2.5 s of where each line should end
(estimated from character counts). Always listen to or spot-check the result.
"""
import os, re, subprocess, sys

take, out_dir, prefix, start = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
lines = sys.argv[5:]
os.makedirs(out_dir, exist_ok=True)

out = subprocess.run(["ffmpeg", "-nostats", "-i", take, "-af",
    "aresample=8000,asetnsamples=n=400,astats=metadata=1:reset=1,"
    "ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-f", "null", "-"],
    capture_output=True, text=True).stdout
rms = [float(x) if x != "-inf" else -120 for x in re.findall(r"RMS_level=([-\d.inf]+)", out)]
quiet = [r < -40 for r in rms]          # 50 ms frames
dur = len(quiet) * 0.05
runs, i = [], 0
while i < len(quiet):
    if quiet[i]:
        j = i
        while j < len(quiet) and quiet[j]:
            j += 1
        runs.append((j - i, i * 0.05, j * 0.05)); i = j
    else:
        i += 1
runs = [r for r in runs if r[1] > 0.3 and r[2] < dur - 0.3]

total = sum(len(l) for l in lines); acc = 0; cuts = []
for l in lines[:-1]:
    acc += len(l); expected = acc / total * dur
    near = [r for r in runs if abs((r[1] + r[2]) / 2 - expected) < 2.5] or runs
    best = max(near, key=lambda r: (r[0], -abs((r[1] + r[2]) / 2 - expected)))
    cuts.append((best[1] + best[2]) / 2)

bounds = [0] + cuts + [dur]
trim = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.06")
for k in range(len(lines)):
    o = os.path.join(out_dir, f"{prefix}{start + k:02d}.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(bounds[k]), "-to", str(bounds[k + 1]),
                    "-i", take, "-af", trim, "-ar", "44100", o], check=True)
    d = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", o]).decode().strip()
    print(o, round(float(d), 2))

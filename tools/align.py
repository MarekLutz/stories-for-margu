"""Make a read-along transcript for a real recording.

    python3 tools/align.py audio/thor-1.en.mp3 scripts/thor-1.en.txt transcripts/thor-1.en.json

It finds the pauses in the recording and fits each script line between
pauses, using how long each line is to decide which pause ends which line.
Works best when there is a short breath of silence between lines.
"""
import json, re, subprocess, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from script import read_script

def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout
    return float(out.strip())

def silences(path, noise="-35dB", min_len=0.3):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af",
                          f"silencedetect=noise={noise}:d={min_len}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(starts, ends))

def align(audio, script_path):
    return align_lines(audio, read_script(script_path))

def align_lines(audio, lines):
    total = duration(audio)
    sil = silences(audio)
    # speech runs from the end of any leading silence to the start of any trailing one
    t0 = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    t1 = sil[-1][0] if sil and sil[-1][1] > total - 0.05 else total
    inner = [(s, e) for s, e in sil if s > t0 and e < t1]
    cands = [(s + e) / 2 for s, e in inner]
    weights = [len(l["text"]) + 12 for l in lines]          # +12: every line has a little run-up
    cum, acc = [], 0
    for w in weights[:-1]:
        acc += w; cum.append(t0 + (t1 - t0) * acc / sum(weights))
    n, m = len(cum), len(cands)
    if m >= n and n > 0:
        INF = float("inf")
        # dp[i][j]: best cost placing boundary i at candidate j
        dp = [[INF] * m for _ in range(n)]; back = [[-1] * m for _ in range(n)]
        for j in range(m):
            dp[0][j] = (cands[j] - cum[0]) ** 2
        for i in range(1, n):
            best, bj = INF, -1
            for j in range(i, m):
                if dp[i - 1][j - 1] < best:
                    best, bj = dp[i - 1][j - 1], j - 1
                dp[i][j] = best + (cands[j] - cum[i]) ** 2; back[i][j] = bj
        j = min(range(n - 1, m), key=lambda k: dp[n - 1][k])
        chosen = []
        for i in range(n - 1, -1, -1):
            chosen.append(j); j = back[i][j]
        chosen.reverse()
        bounds = [inner[k] for k in chosen]
    else:  # too few pauses: fall back to line lengths only
        bounds = [(c, c) for c in cum]
    out, start = [], t0
    for i, l in enumerate(lines):
        end = bounds[i][0] if i < len(bounds) else t1
        out.append({**l, "start": round(start, 2), "end": round(end, 2)})
        if i < len(bounds):
            start = bounds[i][1]
    return out

if __name__ == "__main__":
    audio, script_path, dest = sys.argv[1:4]
    lines = align(audio, script_path)
    json.dump({"lines": lines}, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for l in lines:
        print(f'{l["start"]:7.2f}  {l["end"]:7.2f}  {l["who"]}: {l["text"][:60]}')

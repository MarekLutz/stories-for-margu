"""Join ElevenLabs takes into one episode MP3 and make its read-along transcript.

    python3 tools/stitch.py tools/thor-1.sk.turns.json scripts/thor-1.sk.txt CLIPDIR audio/thor-1.sk.mp3 transcripts/thor-1.sk.json

CLIPDIR holds one file per take, named by take number (01.mp3, 02.mp3, ...),
in the same order as the turns file. Each take's lines are timed inside its
own clip, so a mistake in one take can't shift the rest.
"""
import glob, json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from script import read_script
from align import align_lines, duration

GAP = 0.45          # breath between takes, seconds
SFX_MAX = 4.0       # longest a sound effect may run
RATE = 44100

def clip_for(d, n):
    hits = sorted(glob.glob(os.path.join(d, f"{n:02d}.*")) + glob.glob(os.path.join(d, f"{n:02d}-*")))
    if not hits: sys.exit(f"missing clip for take {n:02d} in {d}")
    return hits[0]

def norm(src, dst, sfx=False):
    af = f"aresample={RATE},aformat=channel_layouts=mono"
    if sfx:
        af += f",atrim=0:{SFX_MAX},afade=t=out:st={SFX_MAX-1}:d=1,volume=0.6"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", af, "-c:a", "pcm_s16le", dst], check=True)

def main(turns_path, script_path, clipdir, out_mp3, out_json):
    takes = json.load(open(turns_path, encoding="utf-8"))
    lines = read_script(script_path)
    need = sum(len(t["who"]) for t in takes if t["kind"] == "tts")
    if need != len(lines): sys.exit(f"script has {len(lines)} lines but takes cover {need}")
    tmp = tempfile.mkdtemp()
    gap = os.path.join(tmp, "gap.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"anullsrc=r={RATE}:cl=mono",
                    "-t", str(GAP), "-c:a", "pcm_s16le", gap], check=True)
    parts, out, t, li = [], [], 0.0, 0
    for n, take in enumerate(takes, 1):
        wav = os.path.join(tmp, f"{n:02d}.wav")
        norm(clip_for(clipdir, n), wav, sfx=take["kind"] == "sfx")
        if take["kind"] == "tts":
            mine = lines[li:li + len(take["who"])]; li += len(mine)
            for l in align_lines(wav, mine):
                out.append({**l, "start": round(l["start"] + t, 2), "end": round(l["end"] + t, 2)})
        parts += [wav, gap]; t += duration(wav) + GAP
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts[:-1]))
    os.makedirs(os.path.dirname(out_mp3) or ".", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-af", "loudnorm=I=-18:TP=-1.5", "-ar", str(RATE), "-c:a", "libmp3lame", "-b:a", "128k", out_mp3], check=True)
    json.dump({"lines": out}, open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{out_mp3}: {duration(out_mp3):.1f}s, {len(out)} lines")

if __name__ == "__main__":
    main(*sys.argv[1:6])

"""Robot-voice demo of a script, with exact line timings. For testing the read-along only.

    python3 tools/demo_tts.py scripts/intro.en.txt en audio/demo-intro.en.mp3 transcripts/demo-intro.en.json
"""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from script import read_script

VOICES = {  # speaker -> (espeak voice variant, pitch, speed)
    "NARRATOR": ("f3", 55, 150), "ROZPRÁVAČ": ("f3", 55, 150),
    "ODIN": ("m3", 25, 130), "THOR": ("m1", 35, 160), "LOKI": ("m4", 70, 175),
    "FREYA": ("f2", 65, 150), "THRYM": ("m2", 15, 120),
}
GAP = 0.45

def main(script_path, lang, mp3, dest):
    lines = read_script(script_path)
    tmp = tempfile.mkdtemp()
    parts, t, out = [], 0.0, []
    for i, l in enumerate(lines):
        var, pitch, speed = VOICES.get(l["who"], ("f1", 50, 150))
        wav = os.path.join(tmp, f"{i:03d}.wav")
        subprocess.run(["espeak-ng", "-v", f"{lang}+{var}", "-p", str(pitch), "-s", str(speed),
                        "-w", wav, l["text"]], check=True)
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                  "-of", "csv=p=0", wav], capture_output=True, text=True).stdout)
        out.append({**l, "start": round(t, 2), "end": round(t + d, 2)})
        parts.append(wav); t += d + GAP
    lst = os.path.join(tmp, "list.txt")
    sil = os.path.join(tmp, "gap.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                    "anullsrc=r=22050:cl=mono", "-t", str(GAP), sil], check=True)
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{p}'\nfile '{sil}'\n")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-ar", "22050", "-ac", "1", "-codec:a", "libmp3lame", "-b:a", "48k", mp3], check=True)
    json.dump({"lines": out}, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{mp3}: {t:.1f}s, {len(out)} lines")

if __name__ == "__main__":
    main(*sys.argv[1:5])

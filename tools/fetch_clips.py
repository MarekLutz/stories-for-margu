"""Download generated takes into a folder as 01.mp3, 02.mp3, ... for stitch.py.

    python3 tools/fetch_clips.py urls.json CLIPDIR

urls.json is a list of download URLs in take order."""
import json, os, sys, urllib.request
urls, d = json.load(open(sys.argv[1])), sys.argv[2]
os.makedirs(d, exist_ok=True)
for n, u in enumerate(urls, 1):
    urllib.request.urlretrieve(u, os.path.join(d, f"{n:02d}.mp3"))
    print(n, "ok")

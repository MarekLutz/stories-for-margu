"""Group a script into ElevenLabs takes: one take per run of lines by the same voice actor,
with stage directions turned into audio tags. Sound cues become their own SFX entries."""
import json, re, sys
ACTOR = {"THOR": "Marek", "THRYM": "Marek", "ODIN": "Marek", "MAREK A ĽUBI": "Marek", "MAREK & LUBI": "Marek",
         "ROZPRÁVAČ": "Lubi", "NARRATOR": "Lubi", "LOKI": "Lubi", "FREYA": "Lubi"}
VOICE_TAG = {"ROZPRÁVAČ": "[warmly]", "NARRATOR": "[warmly]", "LOKI": "[mischievously]", "FREYA": "[proudly]",
             "THOR": "[gruff voice]", "THRYM": "[deep voice] [slowly]", "ODIN": "[elderly voice] [warmly]",
             "MAREK A ĽUBI": "[excited]", "MAREK & LUBI": "[excited]"}
DIR = {"čoraz hlasnejšie": "[getting louder]", "getting louder": "[getting louder]",
       "pomaly a hlboko": "[deep voice] [slowly]", "slow and deep": "[deep voice] [slowly]",
       "uchechtne sa": "[chuckles]", "chuckling": "[chuckles]",
       "veľmi hlasno": "[shouting]", "very loud": "[shouting]",
       "starý a múdry": "[elderly voice] [warmly]", "old and wise": "[elderly voice] [warmly]",
       "hlasno a veselo": "[excited] [shouting]", "loud and cheerful": "[excited] [shouting]",
       "prefíkane": "[mischievously]", "sly": "[mischievously]",
       "BUM": "[thunder]", "BOOM": "[thunder]",
       "frfle": "[grumbling]", "grumbling": "[grumbling]", "mrmle": "[muttering]", "muttering": "[muttering]",
       "užasnuto": "[amazed]", "amazed": "[amazed]", "sladkým hlasom družičky": "[sweetly]",
       "in a sweet bridesmaid voice": "[sweetly]", "sladko": "[sweetly]", "sweetly": "[sweetly]",
       "hlboké zavrčanie": "[growls]", "a low growl": "[growls]", "smeje sa": "[laughs]", "laughing": "[laughs]",
       "šepká": "[whispers]", "whispering": "[whispers]"}
SFX = {"BUM": "One big deep rolling thunder clap", "BOOM": "One big deep rolling thunder clap",
       "jemné svišťanie vetra": "Soft winter wind whooshing over snowy mountains, gentle",
       "jemný vietor": "Soft winter wind whooshing over snowy mountains, gentle",
       "soft wind": "Soft winter wind whooshing over snowy mountains, gentle",
       "dupot kopýt": "Goat hooves galloping on a rocky mountain path, then a low distant rumble of thunder",
       "galloping hooves": "Goat hooves galloping on a rocky mountain path, then a low distant rumble of thunder"}

SPLIT = True   # one take per speaker, so the narrator can use its own voice

def turns(path):
    out, cur = [], None
    for raw in open(path, encoding="utf-8"):
        raw = raw.strip()
        if not raw: continue
        if raw.startswith("("):
            cue = raw.strip("()")
            if cue.startswith(("pauza", "pause")):
                if cur: cur["text"] += " [long pause]"
                continue
            key = next((k for k in SFX if cue.startswith(k)), None)
            cur = None
            out.append({"kind": "sfx", "text": SFX[key] if key else cue}); continue
        who, _, text = raw.partition(":"); who = who.strip(); text = text.strip()
        text = re.sub(r"\(([^)]*)\)", lambda m: DIR.get(m.group(1).strip(), ""), text)
        text = re.sub(r"\s+", " ", text).strip()
        actor = ACTOR[who]
        piece = text if text.startswith("[") else VOICE_TAG[who] + " " + text
        if cur and cur["actor"] == actor and (not SPLIT or cur["who"][-1] == who):
            if who == cur["who"][-1] and not text.startswith("["):
                piece = text
            cur["text"] += " [pause] " + piece; cur["who"].append(who)
        else:
            cur = {"kind": "tts", "actor": actor, "who": [who], "text": piece}; out.append(cur)
    return out

if __name__ == "__main__":
    t = turns(sys.argv[1])
    json.dump(t, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(t), "takes;", sum(1 for x in t if x["kind"]=="tts" and x["actor"]=="Marek"), "Marek,",
          sum(1 for x in t if x["kind"]=="tts" and x["actor"]=="Lubi"), "Lubi,", sum(1 for x in t if x["kind"]=="sfx"), "sfx;",
          sum(len(x["text"]) for x in t if x["kind"]=="tts"), "chars")

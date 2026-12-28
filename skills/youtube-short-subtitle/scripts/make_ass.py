#!/usr/bin/env python3
"""Build TikTok-style ASS subtitles, gaya Hermes (short Ustaz Felix, 11 Des 2026).

Pakai: make_ass.py lines.json out.ass
lines.json: {"hook": "BARIS1\\NBARIS2", "lines": [[mulai, akhir, "teks", "ustaz"], ...]}
Waktu detik relatif ke awal klip, PERSIS ucapan (timestamp kata json3).
Field ke-4 opsional: pembicara. "ustaz"/default = putih + Pop kuning;
"pandji" = cyan terang + Pop cyan. Teks huruf besar semua kena gaya Pop.
"""
import json
import sys

data = json.load(open(sys.argv[1], encoding="utf-8"))
LINES = data["lines"]
HOOK = data.get("hook", "")

hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Noto Sans Black,86,&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,7,3,2,70,70,330,1
Style: Pop,Noto Sans Black,104,&H0000E5FF,&H0000E5FF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,8,4,2,70,70,320,1
Style: SubPandji,Noto Sans Black,86,&H00FFE600,&H00FFE600,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,7,3,2,70,70,330,1
Style: PopPandji,Noto Sans Black,104,&H00FFE600,&H00FFE600,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,8,4,2,70,70,320,1
Style: Hook,Noto Sans Black,112,&H00FFFFFF,&H00FFFFFF,&H000000C0,&HE0000000,-1,0,0,0,100,100,2,0,1,9,6,8,50,50,120,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


ev = []
if HOOK:
    ev.append(f"Dialogue: 1,{ts(0.0)},{ts(4.5)},Hook,,0,0,0,,{{\\fad(120,300)}}{HOOK}")
for line in LINES:
    st, en, txt = line[0], line[1], line[2]
    speaker = line[3] if len(line) > 3 else "ustaz"
    pop = txt.isupper() or "100%" in txt
    if speaker == "pandji":
        style = "PopPandji" if pop else "SubPandji"
    else:
        style = "Pop" if pop else "Sub"
    ev.append(f"Dialogue: 0,{ts(st)},{ts(en)},{style},,0,0,0,,{{\\fad(90,140)}}{txt}")

open(sys.argv[2], "w", encoding="utf-8").write(hdr + "\n".join(ev) + "\n")
print("wrote", sys.argv[2], len(ev), "events")

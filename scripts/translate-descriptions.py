#!/usr/bin/env python3
"""Translate every skill description EN<->ID with DeepL, write data/descriptions.json.

The original-language description is kept verbatim; only the other language
is machine-translated. Requires the DeepL connector CLI (Muse VM).
Glossaries need DeepL Pro, so technical terms are fixed up manually below.
"""
import json, pathlib, re, subprocess, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLI = "/opt/hatch/bin/deepl-connector-cli"
ID_WORDS = set("yang dan untuk saat dengan pengguna gunakan membuat dari ini itu atau tidak pada dalam adalah ketika sebelum sesudah".split())
EN_WORDS = set("the and for when with user use using make from this that or not in is before after".split())

def clean(s): return re.sub(r"\s+", " ", str(s or "")).strip()

def description(d):
    text = (d / "SKILL.md").read_text(errors="ignore")
    m = re.match(r"---\n(.*?)\n---\n?", text, re.S)
    if m:
        try: fm = yaml.safe_load(m.group(1)) or {}
        except Exception: fm = {}
        if clean(fm.get("description")): return clean(fm["description"])
    body = text[m.end():] if m else text
    for para in re.split(r"\n\s*\n", body):
        p = clean(re.sub(r"^#+\s.*$", "", para, flags=re.M))
        if len(p) > 40: return p
    return ""

def lang_of(desc):
    words = set(re.findall(r"[a-z]+", desc.lower()))
    return "id" if len(words & ID_WORDS) > len(words & EN_WORDS) else "en"

def translate(texts, source, target):
    out = []
    batches, batch, size = [], [], 0
    for text in texts:  # DeepL Free: max 5000 characters per request
        if batch and size + len(text) > 4000:
            batches.append(batch); batch, size = [], 0
        batch.append(text); size += len(text)
    if batch: batches.append(batch)
    done = 0
    for batch in batches:
        args = {"text": batch, "sourceLang": source, "targetLangs": [target]}
        r = subprocess.run([CLI, "translate-text", "--arguments-json", json.dumps(args)],
                           capture_output=True, text=True, timeout=300)
        data = json.loads(r.stdout)
        if "translations" not in data.get("structuredContent", {}):
            print("DeepL error:", json.dumps(data)[:500], file=sys.stderr); raise SystemExit(1)
        tr = data["structuredContent"]["translations"][0]["translations"]
        assert len(tr) == len(batch), (len(tr), len(batch))
        out += [t["text"] for t in tr]
        done += len(batch); print(f"{source}->{target} {done}/{len(texts)}", flush=True)
    return out

# Manual glossary fixes for the Indonesian side (DeepL glossary needs Pro)
ID_FIXES = [
    (r"\bketerampilan\b", "skill"),
    (r"\bKeterampilan\b", "Skill"),
]

rows = {}
for d in sorted((ROOT / "skills").iterdir()):
    if d.is_dir() and (d / "SKILL.md").exists():
        desc = description(d)
        rows[d.name] = {"source": lang_of(desc), "en": "", "id": ""}
        rows[d.name][rows[d.name]["source"]] = desc

for source, target in [("en", "id"), ("id", "en")]:
    names = [n for n, r in rows.items() if r["source"] == source]
    texts = [rows[n][source] for n in names]
    for name, translated in zip(names, translate(texts, source.upper(), target.upper())):
        rows[name][target] = clean(translated)

for r in rows.values():
    for pat, rep in ID_FIXES:
        r["id"] = re.sub(pat, rep, r["id"])

out = ROOT / "data" / "descriptions.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n")
print(f"wrote {out} ({len(rows)} skills)")

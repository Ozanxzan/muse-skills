#!/usr/bin/env python3
"""Generate README.md with a detailed section for every skill in skills/."""
import pathlib, re
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

def clean(s):
    return re.sub(r"\s+", " ", str(s or "")).strip()

def parse(d):
    text = (d / "SKILL.md").read_text(errors="ignore")
    name, desc, body = d.name, "", text
    m = re.match(r"---\n(.*?)\n---\n?", text, re.S)
    if m:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except Exception:
            fm = {}
        name = clean(fm.get("name")) or d.name
        desc = clean(fm.get("description"))
        body = text[m.end():]
    if not desc:
        # first non-heading paragraph
        for para in re.split(r"\n\s*\n", body):
            p = clean(re.sub(r"^#+\s.*$", "", para, flags=re.M))
            if len(p) > 40:
                desc = p
                break
    headings = []
    for h in re.findall(r"^##\s+(.+)$", body, re.M):
        h = clean(re.sub(r"[`*_]", "", h))
        if h and h not in headings:
            headings.append(h)
    files = [p for p in d.rglob("*") if p.is_file()]
    subdirs = sorted({p.relative_to(d).parts[0] for p in files if len(p.relative_to(d).parts) > 1})
    return name, desc, headings, len(files), subdirs

rows = []
for d in sorted(SKILLS.iterdir()):
    if d.is_dir() and (d / "SKILL.md").exists():
        rows.append((d.name, *parse(d)))

out = []
out.append("# Muse Skills\n")
out.append("![Maskot Muse yang lucu dengan kotak skill](assets/muse-mascot.webp)\n")
out.append("Kumpulan skill custom Muse (Alpha) milik Zan, diekspor 28 Desember 2026.\n")
out.append(f"- **{len(rows)} skill** di folder [`skills/`](skills/), masing-masing dengan `SKILL.md` dan file pendampingnya.")
out.append("- Skill bawaan sistem Muse dan skill privat/personal tidak dimasukkan.")
out.append("- Setiap skill tetap tunduk pada lisensi dan atribusi aslinya di dalam folder skill tersebut. Repo ini tidak mengklaim lisensi tunggal atas semua isinya.")
out.append("- README ini dibuat otomatis oleh [`scripts/generate-readme.py`](scripts/generate-readme.py); jalankan ulang skrip itu sesudah menambah atau mengubah skill.\n")
out.append("## Cara pakai\n")
out.append("Salin folder skill yang dibutuhkan ke folder skill agenmu, misalnya:\n")
out.append("```bash\ncp -r skills/ponytail ~/.muse/skills/\n```\n")
out.append("Lalu baca `SKILL.md` di dalamnya sebelum dipakai. Skill di repo ini ditulis untuk Muse, jadi nama tool, path, dan aturan kerja di dalamnya mungkin perlu disesuaikan untuk agen lain.\n")
out.append("## Daftar isi\n")
for i, (folder, name, desc, *_rest) in enumerate(rows, 1):
    anchor = re.sub(r"[^a-z0-9_ -]", "", f"{i} {name} {folder}".lower()).replace(" ", "-")
    out.append(f"{i}. [{name}](#{anchor}) (`{folder}`)")
out.append("\n## Penjelasan detail setiap skill\n")
for i, (folder, name, desc, headings, nfiles, subdirs) in enumerate(rows, 1):
    out.append(f"### {i}. {name} (`{folder}`)\n")
    out.append(f"**Fungsi:** {desc}\n" if desc else "**Fungsi:** Lihat `SKILL.md` di folder skill ini.\n")
    if headings:
        out.append("**Isi utama `SKILL.md`:** " + "; ".join(headings[:10]) + ("." if len(headings) <= 10 else f"; dan {len(headings)-10} bagian lain."))
    extra = f" Folder pendamping: {', '.join('`'+s+'/`' for s in subdirs)}." if subdirs else " Tanpa folder pendamping."
    out.append(f"**File:** {nfiles} file di [`skills/{folder}/`](skills/{folder}/), mulai dari [`SKILL.md`](skills/{folder}/SKILL.md).{extra}\n")

(ROOT / "README.md").write_text("\n".join(out) + "\n")
print(f"README.md: {len(rows)} skill")

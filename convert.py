#!/usr/bin/env python3
"""python convert.py <mod folder or PsychEngine/assets> <out folder>   (needs ffmpeg)"""
import json, re, sys, subprocess, tempfile, zipfile
from pathlib import Path

def load(p):
    return json.loads(p.read_text(encoding="utf-8-sig", errors="ignore").rstrip("\0 \n\r\t"))

def audio(files, out):
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for f in files: cmd += ["-i", str(f)]
    if len(files) > 1: cmd += ["-filter_complex", f"amix=inputs={len(files)}:duration=longest:normalize=0"]
    subprocess.run(cmd + ["-ac", "1", "-ar", "22050", "-f", "s16le", str(out)], check=True)

def save(out, engine, name, speed, notes, files):
    if not notes or not files: return print("skipped", name)
    d = out / engine / re.sub(r"[^\w\- ]", "_", name); d.mkdir(parents=True, exist_ok=True)
    (d / "chart.txt").write_text(f"{speed}\n" + "".join(
        f"{int(t)} {l} {int(s)} {p}\n" for t, l, s, p in sorted(notes)))
    audio(files, d / "audio.raw"); print("ok", engine, name, len(notes))

def find_songs(root, song):
    return [f for f in root.rglob("*.ogg") if f.parent.name.lower().replace(" ", "-") == song.lower().replace(" ", "-")]

def psych(root, out, p):
    j = load(p); s = j.get("song", j)
    if not isinstance(s, dict) or "notes" not in s: return
    new = str(s.get("format", "")).startswith("psych_v1")
    notes = []
    for sec in s["notes"]:
        for n in sec.get("sectionNotes", []):
            t, d, sus = n[0], int(n[1]), n[2] if len(n) > 2 else 0
            if d < 0: continue
            player = d % 8 < 4 if new else (d % 8 < 4) == bool(sec.get("mustHitSection"))
            notes.append((t, d % 4, sus or 0, int(player)))
    save(out, "psych", f"{root.name} - {p.stem}", s.get("speed", 1), notes, find_songs(root, p.parent.name))

def vslice(root, out, p):
    song, _, var = p.stem.partition("-chart")
    meta = p.with_name(f"{song}-metadata{var}.json")
    c = load(p)
    chars = load(meta).get("playData", {}).get("characters", {}) if meta.exists() else {}
    oggs = find_songs(root, song)
    inst = chars.get("instrumental", "")
    files = [f for f in oggs if f.stem == ("Inst-" + inst if inst else "Inst")]
    for who in ("player", "opponent"):
        v = f"Voices-{chars.get(who)}{var}"
        files += [f for f in oggs if f.stem == v and f not in files]
    for diff, ns in c["notes"].items():
        sp = c.get("scrollSpeed", {}); sp = sp.get(diff, sp.get("default", 1))
        notes = [(n["t"], int(n["d"]) % 4, n.get("l", 0), int(int(n["d"]) < 4)) for n in ns]
        save(out, "vslice", f"{root.name} - {song}{var} {diff}", sp, notes, files)

src, final = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
tmp = tempfile.TemporaryDirectory(); work = Path(tmp.name)
root, out = src, work / "out"
if src.suffix.lower() == ".zip":
    root = work / "in" / src.stem
    zipfile.ZipFile(src).extractall(root)
for p in root.rglob("*.json"):
    try:
        if "-chart" in p.stem and "notes" in load(p): vslice(root, out, p)
        elif p.parent.parent.name in ("data", "songs") or "data" in p.parts: psych(root, out, p)
    except Exception as e: print("failed", p.name, e)
for engine in ("psych", "vslice"):
    d = out / engine
    if not d.is_dir(): continue
    (final / engine).mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(final / engine / f"{root.name}.zip", "w", zipfile.ZIP_STORED) as z:
        for f in sorted(d.rglob("*")):
            if f.is_file(): z.write(f, f.relative_to(d).as_posix())

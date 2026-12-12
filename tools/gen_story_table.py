# Writes data/story_popups.md: one row per story popup (seat, picture, saved targets, text variants, sender)
# and the smallest set of popups that shows every picture, saved target and set of variants.
# Usage, from the repository root:
#   python tools/gen_story_table.py stellaris_duo/events/duo_story_events.txt stellaris_duo/localisation/english/duo_story_l_english.yml data/story_popups.md
import re, sys, collections
ev_path, loc_path, out_path = sys.argv[1:4]
ev = open(ev_path, encoding="utf-8-sig").read()
labels, texts = {}, collections.defaultdict(dict)
label = None
for line in open(loc_path, encoding="utf-8-sig"):
    s = line.strip()
    if s.startswith("#"):
        label = s.lstrip("# ").strip(); continue
    m = re.match(r'^(duo_story\.(\d+))\.([A-Za-z_.0-9]+):\d*\s+"(.*)"$', s)
    if m:
        pid, key, val = m.group(2), m.group(3), m.group(4)
        texts[pid][key] = val
        if key == "name" and label: labels[pid] = label
code = "\n".join(l.split("#", 1)[0] for l in ev.splitlines())
blocks, depth, start = [], 0, None
for m in re.finditer(r"[{}]", code):
    if m.group() == "{":
        if depth == 0: start = code.rfind("\n", 0, m.start()) + 1
        depth += 1
    else:
        depth -= 1
        if depth == 0 and start is not None:
            blocks.append(code[start:m.end()]); start = None
shown, hidden, sends, pics = [], set(), collections.defaultdict(set), {}
for b in blocks:
    mid = re.search(r"\bid\s*=\s*duo_story\.(\d+)", b)
    if not mid: continue
    i = mid.group(1)
    for t in re.findall(r"id\s*=\s*duo_story\.(\d+)", b)[1:]:
        sends[t].add(i)
    mp = re.search(r"\bpicture\s*=\s*([A-Za-z_0-9]+)", b)
    pics[i] = mp.group(1) if mp else "(none)"
    if re.search(r"hide_window\s*=\s*yes", b): hidden.add(i)
    else: shown.append(i)
rows = []
for i in sorted(shown, key=int):
    t = texts.get(i, {})
    body = " ".join(v for k, v in t.items())
    # A name behind scripted text (common/scripted_loc/duo_story_scripted_loc.txt) counts as its saved target.
    body = re.sub(r"\[Root\.GetDuoStory([A-Z][a-z]+)\]", lambda m: "[duo_story_" + m.group(1).lower() + ".GetName]", body)
    targets = sorted(set(re.findall(r"\[([A-Za-z_0-9]+)\.", body)) - {"Root", "duo_scholar", "duo_industrialist"})
    variants = sorted(k for k in t if k.startswith("desc.") )
    # The comment above the texts names the seat. The id alone does not: where a popup has one text
    # per stretch, the last digit is the stretch (1 to 4) and the digit before it decides the seat.
    named = re.findall(r"Scholar|Industrialist", re.sub(r"\(.*?\)", "", labels.get(i, "")))
    seat = named[0] if named else ("Scholar" if int(i) % 2 == 0 else "Industrialist")
    sent_by = ", ".join(sorted(sends.get(i, []), key=int)) or "(none found)"
    rows.append((i, seat, labels.get(i, ""), pics.get(i, "(none)"), ", ".join(targets) or "-", ", ".join(v[5:] for v in variants) or "-", sent_by))
with open(out_path, "w", encoding="utf-8", newline="\n") as f:
    f.write("# Story popups: one row per popup\n\n")
    f.write("Generated from `stellaris_duo/events/duo_story_events.txt` and `stellaris_duo/localisation/english/duo_story_l_english.yml` for unit 1.3 of `PREGAME.md`. Regenerate after changing either file.\n\n")
    f.write("- **Picture**: the picture key of the popup. A key the game does not have shows as an empty frame.\n")
    f.write("- **Seat**: the nation the popup is written for (an even id is the Scholar's, an odd id the Industrialist's; where a popup has a text per stretch, the last digit is the stretch and the digit before it decides).\n")
    f.write("- **Saved targets**: global event targets the text names besides the two partners. Each must exist before the popup opens, or the name shows empty and the game logs an error.\n")
    f.write("- **Variants**: the popup picks one of these body texts by a global flag (a world taken or destroyed, which crisis).\n")
    f.write("- **Sent by**: the hidden event that sends this popup, as found by a text scan (a router or a detector).\n\n")
    f.write(f"{len(rows)} popups, {len(hidden)} hidden events.\n\n")
    seen_p, seen_t, seen_v, first = set(), set(), set(), []
    for r in rows:
        why = []
        if r[3] not in seen_p: why.append("picture " + r[3]); seen_p.add(r[3])
        for t in r[4].split(", "):
            if t != "-" and t not in seen_t: why.append("target " + t); seen_t.add(t)
        if r[5] != "-" and r[5] not in seen_v: why.append("variants " + r[5] + " (open once with each)"); seen_v.add(r[5])
        if why: first.append((r[0], r[1], "; ".join(why)))
    f.write("## Open these first\n\n")
    f.write(f"The smallest set, in id order, that shows every picture ({len(seen_p)}), every saved target ({len(seen_t)}) and every set of text variants ({len(seen_v)}): {len(first)} popups.\n\n")
    f.write("| Popup | Seat | First to show |\n| --- | --- | --- |\n")
    for r in first:
        f.write("| " + " | ".join(r) + " |\n")
    f.write("\n## All popups\n\n")
    f.write("| Popup | Seat | What it is | Picture | Saved targets | Variants | Sent by |\n| --- | --- | --- | --- | --- | --- | --- |\n")
    for r in rows:
        f.write("| " + " | ".join(r) + " |\n")
print("rows:", len(rows), "| without label:", sum(1 for r in rows if not r[2]), "| never sent:", [r[0] for r in rows if r[6] == "(none found)"][:20])
print("targets needed overall:", sorted({t for r in rows for t in r[4].split(", ") if t != "-"}))
print("pictures:", len(set(r[3] for r in rows)), "| popups without picture:", [r[0] for r in rows if r[3] == "(none)"][:10])

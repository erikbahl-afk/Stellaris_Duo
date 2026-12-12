# Packs both built mods, the two descriptors, an install sheet and a sha256 manifest into one zip.
# Usage, from the repository root (run the generators first):
#   python -I tools/pack.py <install sheet .txt> <commit> <out.zip>
# The descriptors in the pack use a path relative to the user-data folder, so the zip is unpacked
# straight into <userdata>/mod and nothing has to be edited.
# Prints the fingerprint: the number of mod files and a hash over their names and contents.
import hashlib, os, re, sys, zipfile

MODS = ("stellaris_duo", "even_spacing")

def mod_files():
    for mod in MODS:
        for folder, dirs, names in os.walk(mod):
            dirs.sort()
            for n in sorted(names):
                p = os.path.join(folder, n).replace("\\", "/")
                yield p, open(p, "rb").read()

def descriptor(mod):
    text = open(f"{mod}/descriptor.mod", encoding="utf-8-sig").read()
    text = re.sub(r'(?m)^path=.*\n?', "", text).rstrip() + f'\npath="mod/{mod}"\n'
    return text.encode("utf-8")

def main():
    sheet, commit, out = sys.argv[1:4]
    files = list(mod_files())
    h = hashlib.sha256()
    for p, data in files:
        h.update(p.encode() + b"\0" + hashlib.sha256(data).digest())
    entries = files + [(f"{m}.mod", descriptor(m)) for m in MODS] + [("INSTALL_STELLARIS_DUO.txt", open(sheet, "rb").read())]
    manifest = f"# commit {commit}\n" + "".join(f"{hashlib.sha256(d).hexdigest()}  {p}\n" for p, d in entries)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p, d in entries:
            z.writestr(p, d)
        z.writestr("stellaris_duo_MANIFEST.sha256", manifest)
    print(f"files={len(files)} fingerprint={h.hexdigest()[:16]} zip={os.path.getsize(out)} bytes")

main()

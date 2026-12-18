"""CLI: demo | catalog <file.json> | grafico [path] | serve | --version"""
import json, sys
from . import core
from .server import serve, PORT

VERSION = "1.0.0"
HEAD = {"en": "Nebula Catalog — demo (2026-12-18)", "pt": "Catálogo de Nebulosas — demo (2026-12-18)",
        "es": "Catálogo de Nebulosas — demo (2026-12-18)"}

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i + 1]; del args[i:i + 2]
    if lang not in HEAD:
        print("lang must be en|pt|es", file=sys.stderr); return 2
    cmd = args[0] if args else "demo"
    if cmd == "--version":
        print(f"ara1438 {VERSION}"); return 0
    if cmd == "demo":
        d = core.demo()
        print(HEAD[lang])
        for r in d["objects"]:
            print(f"  {r['name']:<28} mag {r['mag']:.1f}  visibility {r['visibility']:.0f}/100  {r['distance_ly']} ly")
        print(json.dumps(d["summary"], ensure_ascii=False))
        return 0
    if cmd == "catalog":
        if len(args) < 2:
            print("usage: catalog <file.json>", file=sys.stderr); return 2
        req = json.load(open(args[1], encoding="utf-8"))
        rows = core.query(max_mag=float(req.get("max_mag", 9.0)), typ=req.get("type"),
                          aperture_mm=float(req.get("aperture_mm", 100.0)),
                          min_score=float(req.get("min_score", 0.0)))
        print(json.dumps({"objects": rows, "summary": core.summary(rows)}, ensure_ascii=False, indent=2))
        return 0
    if cmd == "grafico":
        svg = core.grafico_svg()
        if len(args) > 1:
            open(args[1], "w", encoding="utf-8").write(svg)
        else:
            sys.stdout.write(svg)
        return 0
    if cmd == "serve":
        serve(PORT); return 0
    print(__doc__, file=sys.stderr); return 2

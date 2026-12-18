"""Nebula Catalog core: deep-sky catalog filtering and visibility scoring."""
import math

# name, type, constellation, mag, size_arcmin, distance_ly
CATALOG = [
    ("M42 Orion Nebula", "emission", "Orion", 4.0, 85.0, 1344),
    ("M8 Lagoon Nebula", "emission", "Sagittarius", 6.0, 90.0, 4100),
    ("M57 Ring Nebula", "planetary", "Lyra", 8.8, 1.4, 2300),
    ("M27 Dumbbell Nebula", "planetary", "Vulpecula", 7.5, 8.0, 1360),
    ("M1 Crab Nebula", "supernova-remnant", "Taurus", 8.4, 7.0, 6500),
    ("NGC 7000 North America", "emission", "Cygnus", 4.0, 120.0, 2590),
    ("M45 Pleiades nebulosity", "reflection", "Taurus", 1.6, 110.0, 444),
    ("IC 434 Horsehead", "dark", "Orion", 7.3, 60.0, 1375),
    ("M16 Eagle Nebula", "emission", "Serpens", 6.4, 7.0, 7000),
    ("NGC 7293 Helix Nebula", "planetary", "Aquarius", 7.6, 25.0, 655),
    ("M17 Omega Nebula", "emission", "Sagittarius", 6.0, 46.0, 5500),
    ("NGC 2237 Rosette", "emission", "Monoceros", 9.0, 80.0, 5000),
]
TYPES = ("emission", "planetary", "reflection", "dark", "supernova-remnant")

def surface_brightness(mag, size_arcmin):
    """Mean surface brightness in mag/arcsec^2 (lower = brighter)."""
    if size_arcmin <= 0:
        raise ValueError("size must be positive")
    area_arcsec2 = math.pi * (size_arcmin * 30.0) ** 2
    return mag + 2.5 * math.log10(area_arcsec2)

def limiting_mag(aperture_mm):
    """Rough telescope limiting magnitude for a dark sky."""
    if aperture_mm <= 0:
        raise ValueError("aperture must be positive")
    return 7.5 + 5.0 * math.log10(aperture_mm / 10.0)

def visibility(entry, aperture_mm=100.0, sky_mag=21.0):
    """0-100 score: integrated mag vs limit, penalised by faint surface brightness."""
    name, typ, const, mag, size, dist = entry
    headroom = limiting_mag(aperture_mm) - mag
    sb = surface_brightness(mag, size)
    contrast = sky_mag - sb  # positive when object surface beats the sky
    score = 32.0 + 5.5 * headroom + 5.0 * contrast
    return max(0.0, min(100.0, round(score, 1)))

def size_class(size_arcmin):
    if size_arcmin >= 60: return "huge"
    if size_arcmin >= 20: return "large"
    if size_arcmin >= 5: return "medium"
    return "compact"

def query(max_mag=9.0, typ=None, aperture_mm=100.0, min_score=0.0):
    if typ is not None and typ not in TYPES:
        raise ValueError(f"unknown type: {typ}")
    rows = []
    for e in CATALOG:
        if e[3] > max_mag or (typ and e[1] != typ):
            continue
        score = visibility(e, aperture_mm)
        if score < min_score:
            continue
        rows.append({
            "name": e[0], "type": e[1], "constellation": e[2], "mag": e[3],
            "size_arcmin": e[4], "distance_ly": e[5], "size_class": size_class(e[4]),
            "surface_brightness": round(surface_brightness(e[3], e[4]), 2),
            "visibility": score,
        })
    rows.sort(key=lambda r: -r["visibility"])
    return rows

def summary(rows):
    if not rows:
        return {"count": 0, "brightest": None, "nearest_ly": None, "by_type": {}}
    by = {}
    for r in rows:
        by[r["type"]] = by.get(r["type"], 0) + 1
    return {
        "count": len(rows),
        "brightest": min(rows, key=lambda r: r["mag"])["name"],
        "nearest_ly": min(r["distance_ly"] for r in rows),
        "by_type": by,
    }

def demo():
    rows = query(max_mag=8.0, aperture_mm=100.0)
    return {"reference_date": "2026-12-18", "aperture_mm": 100.0, "max_mag": 8.0,
            "objects": rows, "summary": summary(rows)}

def grafico_svg():
    rows = query(max_mag=10.0, aperture_mm=100.0)[:8]
    W, H, base = 900, 460, 380
    bars = []
    for i, r in enumerate(rows):
        x = 70 + i * 102
        h = r["visibility"] * 2.9
        bars.append(f'<rect x="{x}" y="{base-h:.1f}" width="62" height="{h:.1f}" rx="10" fill="#f472b6" opacity="{0.45+0.06*i:.2f}"/>')
        bars.append(f'<text x="{x+31}" y="{base-h-10:.1f}" fill="#f9a8d4" font-size="17" text-anchor="middle" font-family="monospace">{r["visibility"]:.0f}</text>')
        short = r["name"].split(" ")[0] + " " + (r["name"].split(" ")[1] if r["name"].startswith("NGC") or r["name"].startswith("IC") else "")
        bars.append(f'<text x="{x+31}" y="{base+26}" fill="#cbd5e1" font-size="15" text-anchor="middle" font-family="monospace">{short.strip()}</text>')
    return ("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 900 460\">"
            '<rect width="900" height="460" fill="#0b1020"/>'
            '<text x="70" y="52" fill="#f472b6" font-size="26" font-family="monospace">Nebula Catalog — visibility score (100 mm)</text>'
            + "".join(bars) + "</svg>\n")

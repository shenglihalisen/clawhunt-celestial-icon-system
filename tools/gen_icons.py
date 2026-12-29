#!/usr/bin/env python
"""Generate the deterministic icon geometry for the Celestial Observatory icon system.

Every glyph is composed of geometric primitives on a 24x24 grid with a shared
1.5 px stroke, round caps and joins, 45-degree / circular construction, and a
single starlight-gold accent. No external assets, no fonts, no third-party libs.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "inputs", "data", "icons.json")

# Primitive tuples: (kind, geometry..., role)
# role: p = primary stroke, s = secondary stroke, a = accent stroke, d = accent dot
ICON_ROWS = [
    # ---------------- Group 1: Instruments ----------------
    ("telescope", "折射望远镜", "仪器", [
        ("path", "M4.5 16.8 L14.8 6.5 L17.5 9.2 L7.2 19.5 Z", "p"),
        ("path", "M13.2 8.1 L15.9 10.8", "s"),
        ("path", "M4.5 16.8 L2.8 18.5", "s"),
        ("path", "M11 17.5 L11 21.5 M11 19.5 L8.5 21.8 M11 19.5 L13.5 21.8", "p"),
        ("circle", "19.5", "4.5", "1.1", "d"),
    ]),
    ("astrolabe", "星盘", "仪器", [
        ("circle", "12", "12", "8.5", "p"),
        ("circle", "12", "10.8", "5.2", "s"),
        ("path", "M12 3.5 L12 20.5 M3.5 12 L20.5 12", "s"),
        ("path", "M7.2 16.8 L16.8 7.2", "a"),
        ("circle", "12", "12", "1.4", "d"),
    ]),
    ("armillary", "浑天仪", "仪器", [
        ("circle", "12", "10.5", "7", "p"),
        ("path", "M5 10.5 C8.5 5.5 15.5 5.5 19 10.5 C15.5 15.5 8.5 15.5 5 10.5 Z", "s"),
        ("path", "M12 3.5 L12 17.5", "a"),
        ("path", "M8.5 19.5 L15.5 19.5 M12 17.5 L12 19.5", "p"),
    ]),
    ("equatorial", "赤道仪", "仪器", [
        ("circle", "12.5", "10", "6.2", "p"),
        ("ellipse", "12.5", "10", "6.2", "2.6", "s"),
        ("path", "M8.2 15.8 L17.4 3.8", "a"),
        ("path", "M12.5 16.2 L12.5 20.5 M9 20.5 L16 20.5", "p"),
    ]),
    ("sextant", "六分仪", "仪器", [
        ("path", "M4 18 L18 4 A14 14 0 0 1 20.5 18 Z", "p"),
        ("path", "M4 18 L20.5 18", "p"),
        ("path", "M4 18 L14.5 7.5", "a"),
        ("circle", "4", "18", "1.3", "d"),
    ]),
    ("sundial", "日晷", "仪器", [
        ("path", "M4 17 A8 8 0 0 1 20 17 Z", "p"),
        ("path", "M3 17 L21 17", "p"),
        ("path", "M12 17 L16.5 7.5", "a"),
        ("path", "M8 14.2 L9.3 17 M16 14.2 L14.7 17", "s"),
        ("circle", "16.5", "7.5", "1.1", "d"),
    ]),

    # ---------------- Group 2: Celestial bodies ----------------
    ("crescent", "蛾眉月", "天体", [
        ("path", "M15.5 4.2 A8.2 8.2 0 1 0 19.8 16.2 A6.8 6.8 0 1 1 15.5 4.2 Z", "p"),
        ("path", "M18.2 5 L18.2 7.6 M16.9 6.3 L19.5 6.3", "a"),
        ("circle", "20.5", "11.5", "0.9", "d"),
    ]),
    ("gibbous", "盈凸月", "天体", [
        ("circle", "11.5", "12", "7.5", "p"),
        ("path", "M14.6 5.1 A7.5 7.5 0 0 1 14.6 18.9", "s"),
        ("circle", "19.5", "6.5", "0.9", "d"),
        ("circle", "20.5", "11", "0.7", "a"),
    ]),
    ("saturn", "土星与环", "天体", [
        ("circle", "12", "12", "5.2", "p"),
        ("ellipse", "12", "12", "10", "3.2", "a"),
        ("path", "M8.5 8.9 L15.5 15.1", "s"),
    ]),
    ("comet", "彗星", "天体", [
        ("circle", "7", "17", "3.2", "p"),
        ("path", "M9.4 14.6 L19.5 4.5 M9.8 17.8 L20.5 15.5 M7 13.8 L13 4.5", "a"),
        ("circle", "7", "17", "1", "d"),
    ]),
    ("meteor", "流星", "天体", [
        ("path", "M5 19 L14 10", "a"),
        ("path", "M7 21 L16 12 M4 15 L11 8", "s"),
        ("path", "M16 4 L16.8 7.2 L20 8 L16.8 8.8 L16 12 L15.2 8.8 L12 8 L15.2 7.2 Z", "p"),
    ]),
    ("eclipse", "日全食", "天体", [
        ("circle", "12", "12", "7.5", "a"),
        ("circle", "13.5", "11.2", "5.2", "p"),
        ("path", "M12 2.5 L12 4 M20.5 5.5 L19.2 6.8 M21.5 12 L20 12 M4 12 L2.5 12", "s"),
    ]),

    # ---------------- Group 3: Observation ----------------
    ("star", "四角星", "观测", [
        ("path", "M12 3 L13.9 10.1 L21 12 L13.9 13.9 L12 21 L10.1 13.9 L3 12 L10.1 10.1 Z", "p"),
        ("circle", "19.5", "5", "1", "a"),
        ("circle", "5.5", "18.5", "0.9", "d"),
    ]),
    ("constellation", "星座连线", "观测", [
        ("path", "M4 17 L9 8.5 L14.5 12 L20 5.5 M9 8.5 L17.5 17.5", "s"),
        ("circle", "4", "17", "1.3", "p"),
        ("circle", "9", "8.5", "1.4", "a"),
        ("circle", "14.5", "12", "1.2", "p"),
        ("circle", "20", "5.5", "1.4", "a"),
        ("circle", "17.5", "17.5", "1.1", "p"),
    ]),
    ("galaxy", "旋涡星系", "观测", [
        ("path", "M12 12 C12 8.5 17 7 19 10.5 C21 14 16 19 11 18 C6 17 4 12 7 8.5", "p"),
        ("path", "M12 12 C12 15.5 7 17 5 13.5", "s"),
        ("circle", "12", "12", "1.6", "d"),
    ]),
    ("nebula", "星云", "观测", [
        ("path", "M5 15.5 C3.5 12 6.5 9 10 9.5 C11.5 6.5 16.5 6.5 18 10 C21 10.5 21 15 18 16.5 C15 18.5 7 18.5 5 15.5 Z", "p"),
        ("circle", "9.5", "12.5", "0.9", "d"),
        ("circle", "14.5", "11.5", "0.9", "a"),
        ("circle", "16", "14.5", "0.7", "d"),
    ]),
    ("orbit", "轨道与卫星", "观测", [
        ("circle", "12", "12", "3.2", "p"),
        ("ellipse", "12", "12", "9.5", "4.5", "s"),
        ("circle", "20.5", "10.5", "1.5", "a"),
    ]),
    ("zenith", "天顶弧", "观测", [
        ("path", "M3.5 18 A8.5 8.5 0 0 1 20.5 18", "p"),
        ("path", "M2.5 18 L21.5 18", "s"),
        ("path", "M12 4 L12 9.5", "a"),
        ("circle", "12", "12", "1.3", "d"),
    ]),

    # ---------------- Group 4: Star charts ----------------
    ("compass", "星图罗盘", "星表", [
        ("circle", "12", "12", "8.5", "p"),
        ("path", "M12 5.5 L13.8 10.2 L18.5 12 L13.8 13.8 L12 18.5 L10.2 13.8 L5.5 12 L10.2 10.2 Z", "a"),
        ("circle", "12", "12", "1.1", "d"),
    ]),
    ("chart", "星图册", "星表", [
        ("rect", "4", "4", "16", "16", "2", "p"),
        ("path", "M12 4 L12 20 M4 12 L20 12", "s"),
        ("circle", "8.5", "8.5", "1", "d"),
        ("circle", "16", "8.5", "0.9", "a"),
        ("circle", "15.5", "16", "1", "d"),
    ]),
    ("filter", "窄带滤镜", "星表", [
        ("circle", "11", "13", "6.5", "p"),
        ("path", "M6.5 17.5 L15.5 8.5 M8.5 19.5 L17.5 10.5", "s"),
        ("path", "M15.5 8.5 L20 4 M17.5 10.5 L21 7", "a"),
    ]),
    ("eyepiece", "目镜", "星表", [
        ("rect", "8.5", "4", "7", "4.5", "1", "p"),
        ("path", "M10.5 8.5 L10.5 16 L13.5 16 L13.5 8.5", "s"),
        ("ellipse", "12", "18.5", "5.5", "2", "p"),
        ("circle", "12", "18.5", "1.2", "d"),
    ]),
    ("aperture", "光圈叶片", "星表", [
        ("circle", "12", "12", "8.5", "p"),
        ("path", "M12 3.5 L16.5 10.5 M20.4 7.8 L12.8 10.5 M20.4 16.2 L12.8 13.5 M12 20.5 L7.5 13.5 M3.6 16.2 L11.2 13.5 M3.6 7.8 L11.2 10.5", "s"),
        ("path", "M12 9 L15 12 L12 15 L9 12 Z", "a"),
    ]),
    ("observatory", "天文台圆顶", "星表", [
        ("path", "M4 18 A8 8 0 0 1 20 18 Z", "p"),
        ("path", "M13.5 10.3 L17.5 14.5", "a"),
        ("path", "M3 18 L21 18 M5 21 L19 21", "p"),
        ("path", "M7 18 L7 21 M17 18 L17 21", "s"),
    ]),
]

GROUPS = ["仪器", "天体", "观测", "星表"]
PALETTE = {
    "dark": {"bg": "#0b1220", "panel": "#131d31", "primary": "#e6edf7", "secondary": "#7f93b0", "accent": "#f0c060", "grid": "#22324d"},
    "light": {"bg": "#f4f6fa", "panel": "#ffffff", "primary": "#1b2a41", "secondary": "#6b7f9e", "accent": "#b47a16", "grid": "#dde4f0"},
}


def num(x):
    v = float(x)
    return int(v) if v.is_integer() else v


def prim_to_obj(p):
    k = p[0]
    if k == "line":
        return {"t": "line", "x1": num(p[1]), "y1": num(p[2]), "x2": num(p[3]), "y2": num(p[4]), "r": p[5]}
    if k == "circle":
        return {"t": "circle", "cx": num(p[1]), "cy": num(p[2]), "rad": num(p[3]), "r": p[4]}
    if k == "ellipse":
        return {"t": "ellipse", "cx": num(p[1]), "cy": num(p[2]), "rx": num(p[3]), "ry": num(p[4]), "r": p[5]}
    if k == "rect":
        return {"t": "rect", "x": num(p[1]), "y": num(p[2]), "w": num(p[3]), "h": num(p[4]), "rx": num(p[5]), "r": p[6]}
    if k == "path":
        return {"t": "path", "d": p[1], "r": p[2]}
    raise ValueError("unknown primitive " + k)


def main():
    icons = []
    for cid, name, group, prims in ICON_ROWS:
        icons.append({"id": cid, "name": name, "group": group, "prims": [prim_to_obj(p) for p in prims]})
    data = {
        "system": "celestial-observatory",
        "version": "1.0.0",
        "grid": 24,
        "stroke": 1.5,
        "linecap": "round",
        "linejoin": "round",
        "padding": 2.5,
        "groups": GROUPS,
        "palette": PALETTE,
        "icons": icons,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("generated %d icons -> %s" % (len(icons), OUT))


if __name__ == "__main__":
    main()

"""Tiny GIF87a writer for low-res pixel-art images. No dependencies.

Usage: python3 tools/makegif.py   (writes src/img/*.gif)
"""
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "img")

# palette chars -> RGB
PAL = {
    ".": (0, 128, 128),     # teal (win95 desktop)
    "w": (255, 255, 255),   # white
    "k": (0, 0, 0),         # black
    "g": (0, 128, 0),       # green
    "G": (0, 255, 0),       # bright green
    "y": (255, 255, 0),     # yellow
    "r": (255, 0, 0),       # red
    "b": (0, 0, 128),       # navy
    "s": (192, 192, 192),   # silver
    "o": (128, 128, 0),     # olive
    "B": (0, 0, 255),       # blue
    "m": (128, 0, 0),       # maroon
}


def write_gif(path, rows):
    h, w = len(rows), len(rows[0])
    keys = list(PAL)
    idx = {c: i for i, c in enumerate(keys)}
    colors = [PAL[c] for c in keys] + [(0, 0, 0)] * (128 - len(keys))
    pixels = [idx[c] for row in rows for c in row]

    # Uncompressed LZW: min code size 7 -> 8-bit codes; reset before the table grows.
    clear, eoi = 128, 129
    codes = [clear]
    for i, p in enumerate(pixels):
        if i and i % 120 == 0:
            codes.append(clear)
        codes.append(p)
    codes.append(eoi)
    data = bytes(codes)
    blocks = b"".join(bytes([len(data[i:i + 255])]) + data[i:i + 255]
                      for i in range(0, len(data), 255)) + b"\x00"

    out = b"GIF87a" + w.to_bytes(2, "little") + h.to_bytes(2, "little")
    out += bytes([0xF6, 0, 0])  # global table, 128 entries
    out += b"".join(bytes(c) for c in colors)
    out += b"," + bytes(4) + w.to_bytes(2, "little") + h.to_bytes(2, "little") + b"\x00"
    out += bytes([7]) + blocks + b";"
    with open(path, "wb") as f:
        f.write(out)


def art(s):
    rows = [r for r in s.strip("\n").split("\n")]
    w = max(len(r) for r in rows)
    return [r.ljust(w, ".") for r in rows]


TURTLE = art("""
................................
................................
..........wwwwwwww..............
........wwswwwwswwww............
.......wwwwswwswwwwww...........
......wwswwwwwwwwswwww..www.....
......wwwwsswwsswwwwww.wwkww....
......wwswwwwwwwwswwwwwwwwww....
.......wwwwswwswwwwww..wwww.....
........wwswwwwswwww............
.........ww......ww.............
........www......www............
................................
""")

BOX_REPTO = art("""
gggggggggggggggggggggggg
gyyyyyyyyyyyyyyyyyyyyyyg
gyrrrryrrryrrryrrryyyyyg
gyyyyyyyyyyyyyyyyyyyyyyg
gggggggggggggggggggggggg
gGGGGGGGGGGGGGGGGGGGGGGg
gGwwwwGGGGwwwwGGGGwwwwGg
gGwswwwGGwwswwwGGwwswwwg
gGwwwwGGGGwwwwGGGGwwwwGg
gGGGGGGGGGGGGGGGGGGGGGGg
gGkkkkkkkkkkkkkkkkkkGGGg
gGGGGGGGGGGGGGGGGGGGGGGg
gGkkkkkkkkkkkkGGGGGGGGGg
gGGGGGGGGGGGGGGGGGGGGGGg
gggggggggggggggggggggggg
""")

BOX_DRTURTLE = art("""
bbbbbbbbbbbbbbbbbbbbbbbb
bGGGGGGGGGGGGGGGGGGGGGGb
bGrGrGGGGGGGGGGGGGGGGGGb
bGrrrGGGGwwwwwwwGGGGGGGb
bGrGrGGGwwswwswwwGGGGGGb
bGGGGGGwwwwwwwwwwwGwwGGb
bGGGGGGwwswwwwswwwwwkwGb
bGGGGGGwwwwwwwwwwwGwwGGb
bGGGGGGGwwswwswwwGGGGGGb
bGGGGGGGGwwwwwwwGGGGGGGb
bGGGGGGGGGwGGGwGGGGGGGGb
bGGGGGGGGGGGGGGGGGGGGGGb
bGkkkkkkkkkkkkkkkkkkGGGb
bGGGGGGGGGGGGGGGGGGGGGGb
bbbbbbbbbbbbbbbbbbbbbbbb
""")

BOX_BANQUET = art("""
mmmmmmmmmmmmmmmmmmmmmmmm
myyyyyyyyyyyyyyyyyyyyyym
myoooooyyoooooyyoooooyym
myoooooyyoooooyyoooooyym
myoooooyyoooooyyoooooyym
myyyyyyyyyyyyyyyyyyyyyym
myoooooyyoooooyyyyyyyyym
myoooooyyoooooyykkkkkyym
myoooooyyoooooyyyyyyyyym
myyyyyyyyyyyyyyyyyyyyyym
mmmmmmmmmmmmmmmmmmmmmmmm
""")

BOX_ZILLA = art("""
kkkkkkkkkkkkkkkkkkkkkkkk
kGGGGGGGGGGGGGGGGGGGGGGk
kGBBBBBBBBBBBBBBBBBBBBGk
kGBwwBBwwBBwwBBwwBBBBBGk
kGBwwBBwwBBwwBBwwBBBBBGk
kGBBBBBBBBBBBBBBBBBBBBGk
kGBkkkkkkkkkkkkkkkBBBBGk
kGBBBBBBBBBBBBBBBBBBBBGk
kGGGGGGGGGGGGGGGGGGGGGGk
kkkkkkkkkkkkkkkkkkkkkkkk
""")

UNDER_CONSTRUCTION = art("""
kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk
kyyyykkkyyyykkkyyyykkkyyyykkkyyk
kyyykkkyyyykkkyyyykkkyyyykkkyyyk
kyykkkyyyykkkyyyykkkyyyykkkyyyyk
kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk
""")

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, rows in [
        ("turtle.gif", TURTLE),
        ("reptoguard.gif", BOX_REPTO),
        ("dr-turtle.gif", BOX_DRTURTLE),
        ("banquet-block.gif", BOX_BANQUET),
        ("zilla-turtle-pure.gif", BOX_ZILLA),
        ("construction.gif", UNDER_CONSTRUCTION),
    ]:
        write_gif(os.path.join(OUT, name), rows)
        print("wrote", name, f"{len(rows[0])}x{len(rows)}")

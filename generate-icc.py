#!/usr/bin/env python3
import os, struct
s15 = lambda v: struct.pack(">i", int(round(v * 65536)))
xyz = lambda x, y, z: b"XYZ \x00\x00\x00\x00" + s15(x) + s15(y) + s15(z)
desc = lambda t: b"desc\x00\x00\x00\x00" + struct.pack(">I", len(t) + 1) + t.encode() + b"\x00" * 79
txt = lambda t: b"text\x00\x00\x00\x00" + t.encode() + b"\x00"
curv = lambda g: b"curv\x00\x00\x00\x00" + struct.pack(">IH", 1, int(round(g * 256)))

def make_icc(fn, name, gamma, sw):
    vals = [int(round(max(0.0, min(1.0, (1 - sw) * ((i / 255) ** gamma) + sw * (3 * (i / 255) ** 2 - 2 * (i / 255) ** 3))) * 65535)) for i in range(256)]
    vcgt = b"vcgt\x00\x00\x00\x00" + struct.pack(">IHHH", 0, 3, 256, 2) + struct.pack(">256H", *vals) * 3
    tags = [(b"desc", desc(name)), (b"cprt", txt("Public Domain")), (b"wtpt", xyz(0.95045, 1.0, 1.08905)),
            (b"rXYZ", xyz(0.43607, 0.22250, 0.01393)), (b"gXYZ", xyz(0.38506, 0.71688, 0.09710)),
            (b"bXYZ", xyz(0.14307, 0.06062, 0.71417)), (b"rTRC", curv(2.2)), (b"gTRC", curv(2.2)), (b"bTRC", curv(2.2)), (b"vcgt", vcgt)]
    off, tt, body = 128 + 4 + len(tags) * 12, struct.pack(">I", len(tags)), b""
    for sig, data in tags:
        pad = (4 - len(data) % 4) % 4
        tt += struct.pack(">4sII", sig, off, len(data))
        body += data + b"\x00" * pad
        off += len(data) + pad
    hdr = struct.pack(">I4sI4s4s4s6H4s4sI4s4sQI3i4s44s", 128 + len(tt) + len(body), b"\x00" * 4, 0x02100000, b"mntr", b"RGB ", b"XYZ ",
                      2026, 12, 9, 0, 0, 0, b"acsp", b"APPL", 0, b"none", b"none", 0, 0, int(0.9642 * 65536), 65536, int(0.8249 * 65536), b"none", b"\x00" * 44)
    d = os.path.expanduser("~/.local/share/icc")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, fn), "wb").write(hdr + tt + body)

if __name__ == "__main__":
    make_icc("hp-sunlight-1.icc", "HP Sunlight Level 1", 0.86, 0.25)
    make_icc("hp-sunlight-2.icc", "HP Sunlight Level 2", 0.74, 0.40)
    make_icc("hp-sunlight-3.icc", "HP Sunlight Level 3", 0.62, 0.55)

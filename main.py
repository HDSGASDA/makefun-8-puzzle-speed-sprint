"""8-puzzle exact solver: one table lookup per board.

A board is a permutation of the nine digits 0..8.  Its Lehmer rank is built in
two pieces: the first five digits index a precomputed table of partial ranks
(P5), and the last four digits are counted directly.  That rank indexes a
362880-byte distance table (DIST) holding the breadth-first distance from the
goal 123456780; 255 marks a board that cannot reach the goal, reported as -1.
Both tables travel in tables.b64 (zlib, then base64).
"""
import os
import sys
import zlib
from binascii import a2b_base64

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

with open(os.path.join(HERE, "tables.b64"), "rb") as _fh:
    _raw = zlib.decompress(a2b_base64(_fh.read()))
P5 = memoryview(_raw)[:400000].cast("I")
DIST = _raw[400000:]


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(indir)[0]
    with open(os.path.join(indir, name), "rb") as fh:
        data = fh.read().split(b"\n")
    t = int(data[0])
    p5 = P5
    dist = DIST
    out = []
    ap = out.append
    for line in data[1:t + 1]:
        line = line.strip()
        r = p5[int(line[:5])]
        a, bb, c, e = line[5], line[6], line[7], line[8]
        r += 6 * ((bb < a) + (c < a) + (e < a)) + 2 * ((c < bb) + (e < bb)) + (e < c)
        d = dist[r]
        ap("-1" if d == 255 else str(d))
    with open(os.path.join(outdir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(out))
        fh.write("\n")


main()

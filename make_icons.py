"""Icons for Fairway Ledger: green field, flagstick with red flag, white ball. Stdlib only."""
import json, os, struct, sys, zlib
SIZES = [72, 96, 128, 144, 152, 192, 256, 384, 512]
D = os.path.dirname(os.path.abspath(__file__))

def png(w, h, px):
    raw = b''.join(b'\x00' + bytes(px[y*w*4:(y+1)*w*4]) for y in range(h))
    ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    return b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw, 9)) + ch(b'IEND', b'')

BG = (29, 107, 58); GREEN2 = (47, 143, 80); WHITE = (250, 250, 247); RED = (214, 57, 47); POLE = (235, 235, 230); HOLE = (20, 40, 25)

def motif(u, v):
    # putting green ellipse
    if ((u-.5)/.36)**2 + ((v-.74)/.10)**2 < 1:
        if ((u-.56)/.05)**2 + ((v-.74)/.018)**2 < 1: return HOLE
        return GREEN2
    # pole
    if .545 <= u <= .565 and .2 <= v <= .74: return POLE
    # flag triangle from pole leftwards? -> to the right
    if .565 < u < .80 and .2 <= v <= .38:
        if (v - .2) <= (.09) * (1 - (u - .565)/.235) * 2 and (.38 - v) <= .18: 
            t = (u - .565) / .235
            if .2 + .09*t <= v <= .38 - .09*t: return RED
    # ball
    if ((u-.36)/.085)**2 + ((v-.62)/.085)**2 < 1:
        if ((u-.34)/.012)**2 + ((v-.60)/.012)**2 < 1 or ((u-.38)/.012)**2 + ((v-.63)/.012)**2 < 1: return (215, 215, 210)
        return WHITE
    return None

def draw(S):
    px = bytearray(S*S*4)
    for y in range(S):
        for x in range(S):
            c = motif((x+.5)/S, (y+.5)/S) or BG
            px[(y*S+x)*4:(y*S+x)*4+4] = bytes((*c, 255))
    return png(S, S, px)

os.makedirs(os.path.join(D, 'icons'), exist_ok=True)
data = {}
for s in SIZES:
    data[s] = draw(s)
    open(os.path.join(D, 'icons', f'icon-{s}x{s}.png'), 'wb').write(data[s])
# ICO with embedded PNGs (Vista+)
ico_sizes = [256, 128, 72]
entries = b''; blobs = b''; off = 6 + 16*len(ico_sizes)
for s in ico_sizes:
    b = data[s]
    entries += struct.pack('<BBBBHHII', 0 if s >= 256 else s, 0 if s >= 256 else s, 0, 0, 1, 32, len(b), off)
    blobs += b; off += len(b)
open(os.path.join(D, 'icons', 'app.ico'), 'wb').write(struct.pack('<HHH', 0, 1, len(ico_sizes)) + entries + blobs)
print('icons ok')

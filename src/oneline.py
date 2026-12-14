import cv2, numpy as np, json, sys
from skimage.morphology import skeletonize

NAMES = "dog daisy headphones house clock chairs envelope tools hands road mug sprouts".split()
N8 = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

def strokes(sk):
    pts = set(zip(*np.nonzero(sk)))
    nb = lambda p: [(p[0]+dy, p[1]+dx) for dy, dx in N8 if (p[0]+dy, p[1]+dx) in pts]
    used = set(); out = []
    def edge(a, b): return (a, b) if a < b else (b, a)
    deg = {p: len(nb(p)) for p in pts}
    starts = [p for p in pts if deg[p] != 2] + list(pts)
    for s in starts:
        for n in nb(s):
            if edge(s, n) in used: continue
            path = [s, n]; used.add(edge(s, n)); cur = n
            while deg[cur] == 2:
                nxt = [m for m in nb(cur) if edge(cur, m) not in used]
                if not nxt: break
                used.add(edge(cur, nxt[0])); cur = nxt[0]; path.append(cur)
            out.append(path)
    return [p for p in out if len(p) >= 4]

def simplify(path):
    a = np.array([[x, y] for y, x in path], np.int32).reshape(-1, 1, 2)
    return cv2.approxPolyDP(a, 0.9, False).reshape(-1, 2).tolist()

def chain(paths):
    paths = sorted(paths, key=len, reverse=True)
    full = list(map(tuple, paths.pop(0)))
    while paths:
        F = np.array(full, float); end = F[-1]
        cum = np.r_[0, np.cumsum(np.hypot(*np.diff(F, axis=0).T))]
        best = None
        for i, p in enumerate(paths):
            for rev in (0, 1):
                st = np.array(p[-1 if rev else 0], float)
                dj = np.hypot(*(F - st).T)               # jump from each drawn point
                cost = dj * 1.0 + (cum[-1] - cum) * 0.08  # retrace back along ink is cheap
                k = int(cost.argmin())
                if best is None or cost[k] < best[0]: best = (cost[k], i, rev, k)
        _, i, rev, k = best
        p = paths.pop(i); p = p[::-1] if rev else p
        full += full[k:-1][::-1]          # retrace over existing ink back to point k
        full += list(map(tuple, p))
    return full

res = {}
for n in NAMES:
    im = cv2.imread(f'p/{n}_ink.png', cv2.IMREAD_UNCHANGED)
    m = im[:, :, 3] > 110
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)) > 0
    sk = skeletonize(m)
    sw = max(2.5, 2 * m.sum() / max(sk.sum(), 1) * 0.9)
    ps = [simplify(p) for p in strokes(sk)]
    pts = chain(ps)
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    length = float(sum(np.hypot(*(np.array(pts[i+1]) - pts[i])) for i in range(len(pts)-1)))
    res[n] = dict(w=im.shape[1], h=im.shape[0], d=d, sw=round(sw, 1), len=round(length))
    print(n, len(ps), 'strokes', len(pts), 'pts', round(sw, 1), round(length))
json.dump(res, open('oneline.json', 'w'))

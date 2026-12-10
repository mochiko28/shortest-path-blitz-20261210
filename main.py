import posix
import sys

def bB(n, U, ai, aH):
    d = [[] for _ in range(n)]
    if ai:
        for b, a in zip(U, U):
            d[b].append(a)
    elif aH:
        bJ = 1 << L
        for b, a, h in zip(U, U, U):
            d[b].append(h * bJ + a)
    else:
        for b, a, h in zip(U, U, U):
            d[b].append((h << L) | a)
    return d


bl = '''
def aG(d):
    O = [u] * len(d)
    for b, E in enumerate(d):
        V = -1
        N = u
        for e in E:
            a = e & x
            if a == b:
                continue
            if V != -1 and V != a:
                return None
            V = a
            if e < N:
                N = e
        O[b] = N

    # Each exit must end at a sink or lead straight back to the source.
    for b, e in enumerate(O):
        if e != u:
            aq = O[e & x]
            if aq != u and (aq & x) != b:
                return None
    return O


def bw(O, v, I):
    M = []
    for b, a in zip(v, I):
        e = O[b]
        if b == a:
            M.append(0)
        elif e != u and (e & x) == a:
            M.append(e >> L)
        else:
            M.append(-1)
    return M
'''


bu = '''
def bg(d, b, w, c, H, h):
    c[b] = H
    if not w or not d[b]:
        return

    av = H + u
    if h == 0:
        aP = [b]
        while aP:
            j = aP.pop()
            w.discard(j)
            if not w:
                break
            for a in d[j]:
                if c[a] >= av:
                    c[a] = H
                    aP.append(a)
    else:
        if not H and h >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            az = [b]
            aU = 0
            aT = 127
            for ao, j in enumerate(az):
                aD = c[j] + h
                for a in d[j]:
                    if c[a] >= av:
                        c[a] = aD
                        az.append(a)
                if ao == aT:
                    w.difference_update(az[aU:])
                    if not w:
                        return
                    aU = len(az)
                    aT += 128
            return
        ae = [b]
        aD = H + h
        while ae and w:
            ba = []
            for j in ae:
                w.discard(j)
                if not w:
                    break
                for a in d[j]:
                    if c[a] >= av:
                        c[a] = aD
                        ba.append(a)
            ae = ba
            aD += h


def bS(d, k, h):
    g = {}
    for b, p in k.items():
        c = g[b] = [u] * len(d)
        bg(d, b, p, c, 0, h)
    return g
'''


def bh(E, b):
    N = {}
    for e in E:
        a = e & x
        if a != b and e < N.get(a, u):
            N[a] = e
    return N.values()


def ax(d, b, w, c, H, K, bN=True):
    y = x
    A = H + b
    c[b] = A
    if not w or not d[b]:
        return

    aQ = b + 1
    J = len(w)
    for a in w:
        K[a] = aQ

    E = d[b]
    if len(E) >= 64:
        f = [H + e for e in bh(E, b)]
        for o in f:
            c[o & y] = o
        heapify(f)
    else:
        f = [A]

    while f:
        o = heappop(f)
        j = o & y
        if o != c[j]:
            continue
        if K[j] == aQ:
            J -= 1
            if not J:
                break
        l = o - j
        for e in d[j]:
            a = e & y
            r = l + e
            if r < c[a]:
                c[a] = r
                if bN:
                    aq = d[a]
                    if len(aq) <= 1 and K[a] != aQ:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not aq:
                            continue
                        aW, = aq
                        r += aW - a
                        a = aW & y
                        if r >= c[a]:
                            continue
                        c[a] = r
                heappush(f, r)


bp = '''
def bL(d, b, w, c):
    aJ = {a for a in w if not d[a]}
    w.difference_update(aJ)
    c[b] = b
    f = []
    y = x
    E = d[b]
    if len(E) >= len(d) // 2:
        aF = u
        for o in E:
            a = o & y
            if o < c[a]:
                c[a] = o
        for a, R in enumerate(d):
            if not R or a == b or c[a] == aF:
                continue
            # A return to the source cannot improve any label.
            for e in R:
                if (e & y) != b:
                    f.append(c[a])
                    break
    else:
        for o in bh(E, b):
            a = o & y
            c[a] = o
            if d[a]:
                f.append(o)
    heapify(f)

    aC = None
    while f:
        if not w and aC is None:
            aC = max((c[a] >> L for a in aJ), default=0)
        o = heappop(f)
        if aC is not None and o >> L >= aC:
            break
        j = o & x
        if o != c[j]:
            continue
        w.discard(j)
        if not w and not aJ:
            break
        l = o ^ j
        for e in d[j]:
            a = e & x
            r = l + e
            if r < c[a]:
                c[a] = r
                if d[a]:
                    heappush(f, r)
'''




bs = '''
def bM(d, B, bP):
    c = [u] * len(d)
    ak = [0] * len(d)
    c[B] = B
    f = [B]
    while f:
        o = heappop(f)
        j = o & x
        if o != c[j]:
            continue
        l = o ^ j
        y = ak[j] | bP.get(j, 0)
        ak[j] = y
        for e in d[j]:
            a = e & x
            r = l + e
            if r < c[a]:
                c[a] = r
                ak[a] = y
                heappush(f, r)
    return c, ak


def bz(d, k, B, g, K):
    X = {b: 1 << i for i, b in enumerate(k) if b != B}
    aN, ak = bM(d, B, X)
    g[B] = aN
    del k[B]
    for b, p in k.items():
        c = [u] * len(d)
        S = X[b]
        aS = {a for a in p if ak[a] & S}
        ax(d, b, p - aS, c, 0, K)
        # A suffix of a shortest path is itself shortest.
        H = aN[b] & ~x
        for a in aS:
            c[a] = aN[a] - H
        g[b] = c
    return g
'''


bo = '''
def bF(d, k):
    y = x
    aF = u
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & y) <= b:
                return None

    g = {}
    for b, p in k.items():
        c = g[b] = [aF] * len(d)
        c[b] = b
        aR = max(p, default=b)
        if aR <= b or not d[b]:
            continue
        A = aR
        for e in d[b]:
            a = e & y
            if e < c[a]:
                c[a] = e
                if a < A:
                    A = a
        for j in range(A, aR):
            o = c[j]
            if o != aF:
                l = o - j
                for e in d[j]:
                    a = e & y
                    r = l + e
                    if r < c[a]:
                        c[a] = r
    return g
'''


bq = '''
def bv(d, k):
    g = {}
    X = L
    y = x
    for b, p in k.items():
        c = g[b] = [u] * len(d)
        c[b] = 0
        J = len(p)
        if not J:
            continue
        K = bytearray(len(d))
        for a in p:
            K[a] = 1
        al = ([b], [], [])
        an = []
        l = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while J:
            ab, aO, aI = al
            bE = (ab.append, aO.append, aI.append)
            while an and an[0] >> X <= l:
                ab.append(heappop(an) & y)
            for j in ab:
                if c[j] != l:
                    continue
                if K[j]:
                    J -= 1
                    if not J:
                        break
                for e in d[j]:
                    a = e & y
                    h = e >> X
                    r = l + h
                    if r < c[a]:
                        c[a] = r
                        if h <= 2:
                            bE[h](a)
                        else:
                            heappush(an, (r << X) | a)
            ab.clear()
            if aO or aI:
                al = (aO, aI, ab)
                l += 1
            elif an:
                l = an[0] >> X
            else:
                break
    return g
'''


def aK(d, k):
    exec(bq, globals())
    return bv(d, k)


bt = '''
def bA(d, aw, b, a):
    bG = (d, aw)
    aA = ([u] * len(d), [u] * len(d))
    aA[0][b] = b
    aA[1][a] = a
    af = ([b], [a])
    N = u
    au = 1024
    while af[0] and af[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((af[0][0] >> L) + (af[1][0] >> L)
                >= N >> L):
            return N
        ay = len(af[0]) > len(af[1])
        f = af[ay]
        c = aA[ay]
        bI = aA[not ay]
        o = heappop(f)
        j = o & x
        if o != c[j]:
            continue
        au -= 1
        if not au:
            return None
        l = o - j
        for e in bG[ay][j]:
            V = e & x
            r = l + e
            if r < c[V]:
                c[V] = r
                heappush(f, r)
                bc = bI[V]
                if bc != u:
                    aZ = r + bc - 2 * V
                    if aZ < N:
                        N = aZ
    return N


def bR(d, k):
    # Nearby targets often settle before building a reverse graph would pay off.
    bb = 0
    for b, p in k.items():
        bH = {e & x for e in d[b]}
        bb += len(p - bH)
    if bb < 8:
        return None

    aw = [[] for _ in d]
    for b, R in enumerate(d):
        for e in R:
            a = e & x
            aw[a].append(e - a + b)

    g = {}
    K = [0] * len(d)
    for b, p in k.items():
        c = g[b] = [u] * len(d)
        c[b] = b
        for a in p:
            G = bA(d, aw, b, a)
            if G is None:
                c = g[b] = [u] * len(d)
                ax(d, b, p, c, 0, K)
                break
            if G != u:
                c[a] = G + a
    return g
'''


bn = '''
def bD(d, k):
    g = {}
    # Drain every improvement in a 256-distance block before advancing.
    aa = L + 8
    y = x
    for b, p in k.items():
        c = g[b] = [u] * len(d)
        c[b] = b
        if not p:
            continue
        w = bytearray(len(d))
        for a in p:
            w[a] = 1
        J = len(p)
        al = [[] for _ in range(512)]
        al[0].append(b)
        bd = False
        for R in al:
            for o in R:
                j = o & y
                if o != c[j]:
                    continue
                if w[j]:
                    w[j] = 0
                    J -= 1
                l = o - j
                for e in d[j]:
                    a = e & y
                    r = l + e
                    if r < c[a]:
                        C = r >> aa
                        if C < 512:
                            c[a] = r
                            al[C].append(r)
                        else:
                            bd = True
            if not J:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if bd and J:
            c = g[b] = [u] * len(d)
            ax(d, b, p, c, 0, [0] * len(d))
    return g
'''


bk = '''
def bf(d, b, c):
    y = x
    be = d.copy()
    c[b] = b
    f = [b]
    while f:
        o = heappop(f)
        j = o & y
        E = be[j]
        if not E:
            continue
        be[j] = None
        l = o - j
        for e in E:
            a = e & y
            r = l + e
            if r < c[a]:
                c[a] = r
                heappush(f, r)
'''


bm = '''
def bQ(d, k, B):
    J = set(k)
    J.remove(B)
    ah = {B}
    Q = [B]
    au = 32
    for j in Q:
        for e in d[j]:
            if not au:
                return False
            au -= 1
            a = e & x
            if a not in ah:
                ah.add(a)
                J.discard(a)
                if not J:
                    return True
                Q.append(a)
    return False


def bC(d, k, aV):
    bT = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(k) <= 8
            and 8 <= sum(map(len, k.values())) <= 64):
        exec(bt, globals())
        g = bR(d, k)
        if g is not None:
            return g
    if aV and all(len(p) >= 128 for p in k.values()):
        exec(bn, globals())
        return bD(d, k)
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for j in k:
            if any(e & x <= j for e in d[j][:8]):
                break
        else:
            exec(bo, globals())
            g = bF(d, k)
            if g is not None:
                return g
    g = {}
    K = [0] * len(d)
    if 2 <= len(k) <= 8 and all(len(p) >= 128 for p in k.values()):
        B = min(k)
        if bQ(d, k, B):
            exec(bs, globals())
            return bz(d, k, B, g, K)

    for b, p in k.items():
        c = g[b] = [u] * len(d)
        E = d[b]
        if (p and len(k) == 1 and len(E) >= bT
                and sum(not d[e & x] for e in E) * 2 >= len(E)):
            exec(bp, globals())
            bL(d, b, p, c)
        elif len(d) >= 4096 and len(E) < 64 and 3 * len(p) >= len(d):
            if "bf" not in globals():
                exec(bk, globals())
            bf(d, b, c)
        else:
            ax(d, b, p, c, 0, K, not aV)
    return g
'''

def by(d, v, I, ac, h, ag):
    aa = L if h is None else 0
    if len(ac) <= 8:
        if len(ac) == 1:
            b = next(iter(ac))
            p = set(I)
            p.discard(b)
            k = {b: p}
        else:
            k = {b: set() for b in ac}
            for b, a in zip(v, I):
                if b != a:
                    k[b].add(a)

        if h is not None:
            g = bS(d, k, h)
        elif ag == 1:
            g = aK(d, k)
            aa = 0
        else:
            exec(bm, globals())
            g = bC(d, k, ag == 2)
        if len(g) == 1:
            c = next(iter(g.values()))
            return [-1 if (G := c[a]) == u else G >> aa
                    for a in I]
        return [-1 if (G := g[b][a]) == u else G >> aa
                for b, a in zip(v, I)]

    exec(br, globals())
    return bx(d, v, I, h, aa)


br = '''
def bx(d, v, I, h, aa):
    M = [-1] * len(v)
    k = {}
    for ao, (b, a) in enumerate(zip(v, I)):
        if b == a:
            M[ao] = 0
        else:
            k.setdefault(b, []).append((a, ao))

    c = [u] * len(d)
    K = [0] * len(d) if h is None else None
    H = 0
    for b, p in k.items():
        w = {a for a, _ in p}
        # Labels from earlier searches lie above the current distance window.
        H -= u
        if h is None:
            ax(d, b, w, c, H, K)
        else:
            bg(d, b, w, c, H, h)
        av = H + u
        for a, ao in p:
            G = c[a]
            if G < av:
                M[ao] = (G - H) >> aa
    return M
'''


def bO(d, q, v, I, h, ag):
    ac = set(v)
    if h is None and q >= 1024 and len(ac) * 4 >= len(d):
        exec(bl, globals())
        O = aG(d)
        if O is not None:
            return bw(O, v, I)
    return by(d, v, I, ac, h, ag)


def bj(T, am):
    with open(T, "wb") as P:
        P.write(am)


def D():
    global L, x, u, heapify, heappop, heappush
    if len(sys.argv) > 1:
        aY, aM = sys.argv[1:]
    else:
        aL, = posix.listdir("/input")
        aY = "/input/" + aL
        aM = "/output/" + aL[:-3] + ".out"

    with open(aY, "rb") as aX:
        n, m, q = map(int, aX.readline().split())
        W = aX.read()
    if not m:
        aj = iter(W.split())
        am = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(aj, aj)])
        bj(aM, am)
        posix._exit(0)

    import gc

    gc.disable()
    L = (n - 1).bit_length()
    x = (1 << L) - 1
    u = 10**18 << L

    Z = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and W.endswith(b"\n") and (
            (Y := len(set(W[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(W[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and Y <= 62
            and len(set(W[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        Z = W.rsplit(b"\n", q + 1)
        W = Z.pop(0)
        Z.pop()
        bi = dict.fromkeys(Z)

    ad = 3 * m
    if Z is None:
        F = W.split(None, ad)
        ar = F.pop().split()
    else:
        F = W.split()
        ar = b" ".join(bi).split()
    del W

    v = None
    if Z is None and q >= 8192:
        b = ar[0]
        if b == ar[-2] and ar[::2].count(b) == q:
            v = [int(b)] * q
            I = list(map(int, ar[1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    aB = F[2]
    h = None
    if aB == F[3 * (m // 2) + 2] == F[ad - 1]:
        at = F[2:ad:3]
        if at.count(aB) == m:
            h = int(aB)
        del at
    # This sample selects a strategy. The heap also handles every larger weight.
    if h is not None:
        exec(bu, globals())
    else:
        from _heapq import heapify, heappop, heappush
    ap = (h is None and m >= 1024 and
             sum(z not in (b"0", b"1", b"2")
                 for z in F[2:ad:3 * (m // 16)]) <= 1)
    ag = int(ap)
    if (h is None and not ap and 3 * n <= m <= 5 * n
            and all(len(z) <= 5
                    for z in F[2:ad:3 * max(1, m // 24)])):
        ag = 2
    aH = len(aB) <= 9 and len(F[ad - 1]) <= 9
    if h is not None:
        del F[2:ad:3]
    d = bB(n, map(int, F), h is not None, aH)
    if v is None:
        aE = list(map(int, ar))
        v = aE[::2]
        I = aE[1::2]
    M = bO(d, q, v, I, h, ag)
    if Z is None and len(M) >= 8192:
        am = (b"%d" + b"\n%d" * (len(M) - 1)) % tuple(M)
    else:
        P = map(str, M)
        if Z is not None:
            bK = dict(zip(bi, P))
            P = map(bK.__getitem__, Z)
        am = "\n".join(P).encode()
    bj(aM, am)
    posix._exit(0)


if __name__ == "__main__":
    D()

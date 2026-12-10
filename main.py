import posix
import sys

def bC(n, V, ai, aI):
    d = [[] for _ in range(n)]
    if ai:
        for b, a in zip(V, V):
            d[b].append(a)
    elif aI:
        bK = 1 << L
        for b, a, g in zip(V, V, V):
            d[b].append(g * bK + a)
    else:
        for b, a, g in zip(V, V, V):
            d[b].append((g << L) | a)
    return d


bm = '''
def aH(d):
    O = [v] * len(d)
    for b, E in enumerate(d):
        W = -1
        N = v
        for e in E:
            a = e & x
            if a == b:
                continue
            if W != -1 and W != a:
                return None
            W = a
            if e < N:
                N = e
        O[b] = N

    # Each exit must end at a sink or lead straight back to the source.
    for b, e in enumerate(O):
        if e != v:
            aq = O[e & x]
            if aq != v and (aq & x) != b:
                return None
    return O


def bx(O, u, I):
    M = []
    for b, a in zip(u, I):
        e = O[b]
        if b == a:
            M.append(0)
        elif e != v and (e & x) == a:
            M.append(e >> L)
        else:
            M.append(-1)
    return M
'''


bv = '''
def bh(d, b, w, c, H, g):
    c[b] = H
    if not w or not d[b]:
        return

    av = H + v
    if g == 0:
        aQ = [b]
        while aQ:
            j = aQ.pop()
            w.discard(j)
            if not w:
                break
            for a in d[j]:
                if c[a] >= av:
                    c[a] = H
                    aQ.append(a)
    else:
        if not H and g >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            az = [b]
            aV = 0
            aU = 127
            for ao, j in enumerate(az):
                aD = c[j] + g
                for a in d[j]:
                    if c[a] >= av:
                        c[a] = aD
                        az.append(a)
                if ao == aU:
                    w.difference_update(az[aV:])
                    if not w:
                        return
                    aV = len(az)
                    aU += 128
            return
        af = [b]
        aD = H + g
        while af and w:
            bb = []
            for j in af:
                w.discard(j)
                if not w:
                    break
                for a in d[j]:
                    if c[a] >= av:
                        c[a] = aD
                        bb.append(a)
            af = bb
            aD += g


def bT(d, k, g):
    h = {}
    for b, p in k.items():
        c = h[b] = [v] * len(d)
        bh(d, b, p, c, 0, g)
    return h
'''


aG = '''
def bi(E, b):
    N = {}
    for e in E:
        a = e & x
        if a != b and e < N.get(a, v):
            N[a] = e
    return N.values()


def ax(d, b, w, c, H, K, bO=True):
    y = x
    A = H + b
    c[b] = A
    if not w or not d[b]:
        return

    aR = b + 1
    J = len(w)
    for a in w:
        K[a] = aR

    E = d[b]
    if len(E) >= 64:
        f = [H + e for e in bi(E, b)]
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
        if K[j] == aR:
            J -= 1
            if not J:
                break
        l = o - j
        for e in d[j]:
            a = e & y
            r = l + e
            if r < c[a]:
                c[a] = r
                if bO:
                    aq = d[a]
                    if len(aq) <= 1 and K[a] != aR:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not aq:
                            continue
                        aX, = aq
                        r += aX - a
                        a = aX & y
                        if r >= c[a]:
                            continue
                        c[a] = r
                heappush(f, r)
'''


bq = '''
def bM(d, b, w, c):
    aK = {a for a in w if not d[a]}
    w.difference_update(aK)
    c[b] = b
    f = []
    y = x
    E = d[b]
    if len(E) >= len(d) // 2:
        aF = v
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
        for o in bi(E, b):
            a = o & y
            c[a] = o
            if d[a]:
                f.append(o)
    heapify(f)

    aC = None
    while f:
        if not w and aC is None:
            aC = max((c[a] >> L for a in aK), default=0)
        o = heappop(f)
        if aC is not None and o >> L >= aC:
            break
        j = o & x
        if o != c[j]:
            continue
        w.discard(j)
        if not w and not aK:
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




bt = '''
def bN(d, B, bQ):
    c = [v] * len(d)
    ak = [0] * len(d)
    c[B] = B
    f = [B]
    while f:
        o = heappop(f)
        j = o & x
        if o != c[j]:
            continue
        l = o ^ j
        y = ak[j] | bQ.get(j, 0)
        ak[j] = y
        for e in d[j]:
            a = e & x
            r = l + e
            if r < c[a]:
                c[a] = r
                ak[a] = y
                heappush(f, r)
    return c, ak


def bA(d, k, B, h, K):
    Y = {b: 1 << i for i, b in enumerate(k) if b != B}
    aO, ak = bN(d, B, Y)
    h[B] = aO
    del k[B]
    for b, p in k.items():
        c = [v] * len(d)
        S = Y[b]
        aT = {a for a in p if ak[a] & S}
        ax(d, b, p - aT, c, 0, K)
        # A suffix of a shortest path is itself shortest.
        H = aO[b] & ~x
        for a in aT:
            c[a] = aO[a] - H
        h[b] = c
    return h
'''


bp = '''
def bG(d, k):
    y = x
    aF = v
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & y) <= b:
                return None

    h = {}
    for b, p in k.items():
        c = h[b] = [aF] * len(d)
        c[b] = b
        aS = max(p, default=b)
        if aS <= b or not d[b]:
            continue
        A = aS
        for e in d[b]:
            a = e & y
            if e < c[a]:
                c[a] = e
                if a < A:
                    A = a
        for j in range(A, aS):
            o = c[j]
            if o != aF:
                l = o - j
                for e in d[j]:
                    a = e & y
                    r = l + e
                    if r < c[a]:
                        c[a] = r
    return h
'''


br = '''
def bw(d, k):
    h = {}
    Y = L
    y = x
    for b, p in k.items():
        c = h[b] = [v] * len(d)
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
            ad, aP, aJ = al
            bF = (ad.append, aP.append, aJ.append)
            while an and an[0] >> Y <= l:
                ad.append(heappop(an) & y)
            for j in ad:
                if c[j] != l:
                    continue
                if K[j]:
                    J -= 1
                    if not J:
                        break
                for e in d[j]:
                    a = e & y
                    g = e >> Y
                    r = l + g
                    if r < c[a]:
                        c[a] = r
                        if g <= 2:
                            bF[g](a)
                        else:
                            heappush(an, (r << Y) | a)
            ad.clear()
            if aP or aJ:
                al = (aP, aJ, ad)
                l += 1
            elif an:
                l = an[0] >> Y
            else:
                break
    return h
'''


def aL(d, k):
    exec(br, globals())
    return bw(d, k)


bu = '''
def bB(d, aw, b, a):
    bH = (d, aw)
    aA = ([v] * len(d), [v] * len(d))
    aA[0][b] = b
    aA[1][a] = a
    ag = ([b], [a])
    N = v
    au = 1024
    while ag[0] and ag[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((ag[0][0] >> L) + (ag[1][0] >> L)
                >= N >> L):
            return N
        ay = len(ag[0]) > len(ag[1])
        f = ag[ay]
        c = aA[ay]
        bJ = aA[not ay]
        o = heappop(f)
        j = o & x
        if o != c[j]:
            continue
        au -= 1
        if not au:
            return None
        l = o - j
        for e in bH[ay][j]:
            W = e & x
            r = l + e
            if r < c[W]:
                c[W] = r
                heappush(f, r)
                bd = bJ[W]
                if bd != v:
                    ba = r + bd - 2 * W
                    if ba < N:
                        N = ba
    return N


def bS(d, k):
    # Nearby targets often settle before building a reverse graph would pay off.
    bc = 0
    for b, p in k.items():
        bI = {e & x for e in d[b]}
        bc += len(p - bI)
    if bc < 8:
        return None

    aw = [[] for _ in d]
    for b, R in enumerate(d):
        for e in R:
            a = e & x
            aw[a].append(e - a + b)

    h = {}
    K = [0] * len(d)
    for b, p in k.items():
        c = h[b] = [v] * len(d)
        c[b] = b
        for a in p:
            G = bB(d, aw, b, a)
            if G is None:
                c = h[b] = [v] * len(d)
                ax(d, b, p, c, 0, K)
                break
            if G != v:
                c[a] = G + a
    return h
'''


bo = '''
def bE(d, k):
    h = {}
    # Drain every improvement in a 256-distance block before advancing.
    ac = L + 8
    y = x
    for b, p in k.items():
        c = h[b] = [v] * len(d)
        c[b] = b
        if not p:
            continue
        w = bytearray(len(d))
        for a in p:
            w[a] = 1
        J = len(p)
        al = [[] for _ in range(512)]
        al[0].append(b)
        be = False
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
                        C = r >> ac
                        if C < 512:
                            c[a] = r
                            al[C].append(r)
                        else:
                            be = True
            if not J:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if be and J:
            c = h[b] = [v] * len(d)
            ax(d, b, p, c, 0, [0] * len(d))
    return h
'''


bl = '''
def bg(d, b, c):
    y = x
    bf = d.copy()
    c[b] = b
    f = [b]
    while f:
        o = heappop(f)
        j = o & y
        E = bf[j]
        if not E:
            continue
        bf[j] = None
        l = o - j
        for e in E:
            a = e & y
            r = l + e
            if r < c[a]:
                c[a] = r
                heappush(f, r)
'''


bn = '''
def bR(d, k, B):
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


def bD(d, k, aW):
    bU = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(k) <= 8
            and 8 <= sum(map(len, k.values())) <= 64):
        exec(bu, globals())
        h = bS(d, k)
        if h is not None:
            return h
    if aW and all(len(p) >= 128 for p in k.values()):
        exec(bo, globals())
        return bE(d, k)
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for j in k:
            if any(e & x <= j for e in d[j][:8]):
                break
        else:
            exec(bp, globals())
            h = bG(d, k)
            if h is not None:
                return h
    h = {}
    K = [0] * len(d)
    if 2 <= len(k) <= 8 and all(len(p) >= 128 for p in k.values()):
        B = min(k)
        if bR(d, k, B):
            exec(bt, globals())
            return bA(d, k, B, h, K)

    for b, p in k.items():
        c = h[b] = [v] * len(d)
        E = d[b]
        if (p and len(k) == 1 and len(E) >= bU
                and sum(not d[e & x] for e in E) * 2 >= len(E)):
            exec(bq, globals())
            bM(d, b, p, c)
        elif len(d) >= 4096 and len(E) < 64 and 3 * len(p) >= len(d):
            if "bg" not in globals():
                exec(bl, globals())
            bg(d, b, c)
        else:
            ax(d, b, p, c, 0, K, not aW)
    return h
'''

def bz(d, u, I, aa, g, ab):
    ac = L if g is None else 0
    if g is None and (ab != 1 or len(aa) > 8):
        exec(aG, globals())
    if len(aa) <= 8:
        if len(aa) == 1:
            b = next(iter(aa))
            p = set(I)
            p.discard(b)
            k = {b: p}
        else:
            k = {b: set() for b in aa}
            for b, a in zip(u, I):
                if b != a:
                    k[b].add(a)

        if g is not None:
            h = bT(d, k, g)
        elif ab == 1:
            h = aL(d, k)
            ac = 0
        else:
            exec(bn, globals())
            h = bD(d, k, ab == 2)
        if len(h) == 1:
            c = next(iter(h.values()))
            return [-1 if (G := c[a]) == v else G >> ac
                    for a in I]
        return [-1 if (G := h[b][a]) == v else G >> ac
                for b, a in zip(u, I)]

    exec(bs, globals())
    return by(d, u, I, g, ac)


bs = '''
def by(d, u, I, g, ac):
    M = [-1] * len(u)
    k = {}
    for ao, (b, a) in enumerate(zip(u, I)):
        if b == a:
            M[ao] = 0
        else:
            k.setdefault(b, []).append((a, ao))

    c = [v] * len(d)
    K = [0] * len(d) if g is None else None
    H = 0
    for b, p in k.items():
        w = {a for a, _ in p}
        # Labels from earlier searches lie above the current distance window.
        H -= v
        if g is None:
            ax(d, b, w, c, H, K)
        else:
            bh(d, b, w, c, H, g)
        av = H + v
        for a, ao in p:
            G = c[a]
            if G < av:
                M[ao] = (G - H) >> ac
    return M
'''


def bP(d, q, u, I, g, ab):
    aa = set(u)
    if g is None and q >= 1024 and len(aa) * 4 >= len(d):
        exec(bm, globals())
        O = aH(d)
        if O is not None:
            return bx(O, u, I)
    return bz(d, u, I, aa, g, ab)


def bk(T, am):
    with open(T, "wb") as P:
        P.write(am)


def D():
    global L, x, v, heapify, heappop, heappush
    if len(sys.argv) > 1:
        aZ, aN = sys.argv[1:]
    else:
        aM, = posix.listdir("/input")
        aZ = "/input/" + aM
        aN = "/output/" + aM[:-3] + ".out"

    with open(aZ, "rb") as aY:
        n, m, q = map(int, aY.readline().split())
        X = aY.read()
    if not m:
        aj = iter(X.split())
        am = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(aj, aj)])
        bk(aN, am)
        posix._exit(0)

    import gc

    gc.disable()
    L = (n - 1).bit_length()
    x = (1 << L) - 1
    v = 10**18 << L

    Z = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and X.endswith(b"\n") and (
            (U := len(set(X[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(X[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and U <= 62
            and len(set(X[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        Z = X.rsplit(b"\n", q + 1)
        X = Z.pop(0)
        Z.pop()
        bj = dict.fromkeys(Z)

    ae = 3 * m
    if Z is None:
        F = X.split(None, ae)
        ar = F.pop().split()
    else:
        F = X.split()
        ar = b" ".join(bj).split()
    del X

    u = None
    if Z is None and q >= 8192:
        b = ar[0]
        if b == ar[-2] and ar[::2].count(b) == q:
            u = [int(b)] * q
            I = list(map(int, ar[1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    aB = F[2]
    g = None
    if aB == F[3 * (m // 2) + 2] == F[ae - 1]:
        at = F[2:ae:3]
        if at.count(aB) == m:
            g = int(aB)
        del at
    # This sample selects a strategy. The heap also handles every larger weight.
    if g is not None:
        exec(bv, globals())
    else:
        from _heapq import heapify, heappop, heappush
    ap = (g is None and m >= 1024 and
             sum(z not in (b"0", b"1", b"2")
                 for z in F[2:ae:3 * (m // 16)]) <= 1)
    ab = int(ap)
    if (g is None and not ap and 3 * n <= m <= 5 * n
            and all(len(z) <= 5
                    for z in F[2:ae:3 * max(1, m // 24)])):
        ab = 2
    aI = len(aB) <= 9 and len(F[ae - 1]) <= 9
    if g is not None:
        del F[2:ae:3]
    d = bC(n, map(int, F), g is not None, aI)
    if u is None:
        aE = list(map(int, ar))
        u = aE[::2]
        I = aE[1::2]
    M = bP(d, q, u, I, g, ab)
    if Z is None and len(M) >= 8192:
        am = (b"%d" + b"\n%d" * (len(M) - 1)) % tuple(M)
    else:
        P = map(str, M)
        if Z is not None:
            bL = dict(zip(bj, P))
            P = map(bL.__getitem__, Z)
        am = "\n".join(P).encode()
    bk(aN, am)
    posix._exit(0)


if __name__ == "__main__":
    D()

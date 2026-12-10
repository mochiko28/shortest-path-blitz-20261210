import posix
import sys

def bt(n, S, af, aC):
    d = [[] for _ in range(n)]
    if af:
        for a, b in zip(S, S):
            d[a].append(b)
    elif aC:
        bB = 1 << J
        for a, b, h in zip(S, S, S):
            d[a].append(h * bB + b)
    else:
        for a, b, h in zip(S, S, S):
            d[a].append((h << J) | b)
    return d


bd = '''
def aB(d):
    N = [u] * len(d)
    for a, Q in enumerate(d):
        T = -1
        M = u
        for e in Q:
            b = e & w
            if b == a:
                continue
            if T != -1 and T != b:
                return None
            T = b
            if e < M:
                M = e
        N[a] = M

    # Each exit must end at a sink or lead straight back to the source.
    for a, e in enumerate(N):
        if e != u:
            aR = N[e & w]
            if aR != u and (aR & w) != a:
                return None
    return N


def bo(N, v, E):
    L = []
    for a, b in zip(v, E):
        e = N[a]
        if a == b:
            L.append(0)
        elif e != u and (e & w) == b:
            L.append(e >> J)
        else:
            L.append(-1)
    return L
'''


bm = '''
def aV(d, a, x, c, H, h):
    c[a] = H
    if not x or not d[a]:
        return

    az = H + u
    if h == 0:
        aI = [a]
        while aI and x:
            j = aI.pop()
            x.discard(j)
            if not x:
                break
            for b in d[j]:
                if c[b] >= az:
                    c[b] = H
                    aI.append(b)
    else:
        al = [a]
        aO = H + h
        while al and x:
            aP = []
            for j in al:
                x.discard(j)
                if not x:
                    break
                for b in d[j]:
                    if c[b] >= az:
                        c[b] = aO
                        aP.append(b)
            al = aP
            aO += h


def bJ(d, k, h):
    g = {}
    for a, o in k.items():
        c = g[a] = [u] * len(d)
        aV(d, a, o, c, 0, h)
    return g
'''


def aW(Q, a):
    M = {}
    for e in Q:
        b = e & w
        if b != a and e < M.get(b, u):
            M[b] = e
    return M.values()


def at(d, a, x, c, H, K):
    G = w
    F = H + a
    c[a] = F
    if not x or not d[a]:
        return

    aZ = a + 1
    I = len(x)
    for b in x:
        K[b] = aZ

    Q = d[a]
    if len(Q) >= 64:
        f = [H + e for e in aW(Q, a)]
        for p in f:
            c[p & G] = p
        heapify(f)
    else:
        f = [F]

    while f:
        p = heappop(f)
        j = p & G
        if p != c[j]:
            continue
        if K[j] == aZ:
            I -= 1
            if not I:
                break
        l = p - j
        for e in d[j]:
            b = e & G
            r = l + e
            if r < c[b]:
                c[b] = r
                heappush(f, r)


bh = '''
def bD(d, a, x, c):
    aD = {b for b in x if not d[b]}
    x.difference_update(aD)
    c[a] = a
    f = []
    for p in aW(d[a], a):
        b = p & w
        c[b] = p
        if d[b]:
            f.append(p)
    heapify(f)

    ay = None
    while f:
        if not x and ay is None:
            ay = max((c[b] >> J for b in aD), default=0)
        p = heappop(f)
        if ay is not None and p >> J >= ay:
            break
        j = p & w
        if p != c[j]:
            continue
        x.discard(j)
        if not x and not aD:
            break
        l = p ^ j
        for e in d[j]:
            b = e & w
            r = l + e
            if r < c[b]:
                c[b] = r
                if d[b]:
                    heappush(f, r)
'''




bk = '''
def bE(d, z, bG):
    c = [u] * len(d)
    ah = [0] * len(d)
    c[z] = z
    f = [z]
    while f:
        p = heappop(f)
        j = p & w
        if p != c[j]:
            continue
        l = p ^ j
        G = ah[j] | bG.get(j, 0)
        ah[j] = G
        for e in d[j]:
            b = e & w
            r = l + e
            if r < c[b]:
                c[b] = r
                ah[b] = G
                heappush(f, r)
    return c, ah


def br(d, k, z, g, K):
    W = {a: 1 << i for i, a in enumerate(k) if a != z}
    aH, ah = bE(d, z, W)
    g[z] = aH
    del k[z]
    for a, o in k.items():
        c = [u] * len(d)
        P = W[a]
        aJ = {b for b in o if ah[b] & P}
        at(d, a, o - aJ, c, 0, K)
        # A suffix of a shortest path is itself shortest.
        H = aH[a] & ~w
        for b in aJ:
            c[b] = aH[b] - H
        g[a] = c
    return g
'''


bg = '''
def bx(d, k):
    # Increasing edges let us settle labels in vertex order.
    for a in range(len(d) - 1, -1, -1):
        for e in d[a]:
            if (e & w) <= a:
                return None

    g = {}
    for a, o in k.items():
        c = g[a] = [u] * len(d)
        c[a] = a
        for j in range(a, max(o, default=a)):
            p = c[j]
            if p != u:
                l = p ^ j
                for e in d[j]:
                    b = e & w
                    r = l + e
                    if r < c[b]:
                        c[b] = r
    return g
'''


bi = '''
def bn(d, k):
    g = {}
    W = J
    G = w
    for a, o in k.items():
        c = g[a] = [u] * len(d)
        c[a] = 0
        I = len(o)
        if not I:
            continue
        K = bytearray(len(d))
        for b in o:
            K[b] = 1
        aa = ([a], [], [])
        ak = []
        l = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while I:
            ai, aY, aN = aa
            while ak and ak[0] >> W <= l:
                ai.append(heappop(ak) & G)
            for j in ai:
                if c[j] != l:
                    continue
                if K[j]:
                    I -= 1
                    if not I:
                        break
                for e in d[j]:
                    b = e & G
                    h = e >> W
                    r = l + h
                    if r < c[b]:
                        c[b] = r
                        if h <= 2:
                            aa[h].append(b)
                        else:
                            heappush(ak, (r << W) | b)
            ai.clear()
            if aY or aN:
                aa = (aY, aN, ai)
                l += 1
            elif ak:
                l = ak[0] >> W
            else:
                break
    return g
'''


def aE(d, k):
    exec(bi, globals())
    return bn(d, k)


bl = '''
def bs(d, ar, a, b):
    by = (d, ar)
    av = ([u] * len(d), [u] * len(d))
    av[0][a] = a
    av[1][b] = b
    ad = ([a], [b])
    M = u
    aq = 1024
    while ad[0] and ad[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((ad[0][0] >> J) + (ad[1][0] >> J)
                >= M >> J):
            return M
        au = len(ad[0]) > len(ad[1])
        f = ad[au]
        c = av[au]
        bA = av[not au]
        p = heappop(f)
        j = p & w
        if p != c[j]:
            continue
        aq -= 1
        if not aq:
            return None
        l = p - j
        for e in by[au][j]:
            T = e & w
            r = l + e
            if r < c[T]:
                c[T] = r
                heappush(f, r)
                aS = bA[T]
                if aS != u:
                    aM = r + aS - 2 * T
                    if aM < M:
                        M = aM
    return M


def bI(d, k):
    # Nearby targets often settle before building a reverse graph would pay off.
    aQ = 0
    for a, o in k.items():
        bz = {e & w for e in d[a]}
        aQ += len(o - bz)
    if aQ < 8:
        return None

    ar = [[] for _ in d]
    for a, ao in enumerate(d):
        for e in ao:
            b = e & w
            ar[b].append(e - b + a)

    g = {}
    K = [0] * len(d)
    for a, o in k.items():
        c = g[a] = [u] * len(d)
        c[a] = a
        for b in o:
            D = bs(d, ar, a, b)
            if D is None:
                c = g[a] = [u] * len(d)
                at(d, a, o, c, 0, K)
                break
            if D != u:
                c[b] = D + b
    return g
'''


bf = '''
def bv(d, k):
    g = {}
    # Drain every improvement in a 256-distance block before advancing.
    Z = J + 8
    G = w
    for a, o in k.items():
        c = g[a] = [u] * len(d)
        c[a] = a
        if not o:
            continue
        x = bytearray(len(d))
        for b in o:
            x[b] = 1
        I = len(o)
        aa = [[] for _ in range(512)]
        aa[0].append(a)
        aT = False
        for ao in aa:
            for p in ao:
                j = p & G
                if p != c[j]:
                    continue
                if x[j]:
                    x[j] = 0
                    I -= 1
                l = p - j
                for e in d[j]:
                    b = e & G
                    r = l + e
                    if r < c[b]:
                        A = r >> Z
                        if A < 512:
                            c[b] = r
                            aa[A].append(r)
                        else:
                            aT = True
            if not I:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if aT and I:
            c = g[a] = [u] * len(d)
            at(d, a, o, c, 0, [0] * len(d))
    return g
'''


bc = '''
def aU(d, a, c):
    G = w
    c[a] = a
    f = [a]
    while f:
        p = heappop(f)
        j = p & G
        if p != c[j]:
            continue
        l = p - j
        for e in d[j]:
            b = e & G
            r = l + e
            if r < c[b]:
                c[b] = r
                heappush(f, r)
'''


be = '''
def bH(d, k, z):
    I = set(k)
    I.remove(z)
    aX = {z}
    U = [z]
    aq = 32
    for j in U:
        for e in d[j]:
            if not aq:
                return False
            aq -= 1
            b = e & w
            if b not in aX:
                aX.add(b)
                I.discard(b)
                if not I:
                    return True
                U.append(b)
    return False


def bu(d, k, bw):
    bK = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(k) <= 8
            and 8 <= sum(map(len, k.values())) <= 64):
        exec(bl, globals())
        g = bI(d, k)
        if g is not None:
            return g
    if bw and all(len(o) >= 128 for o in k.values()):
        exec(bf, globals())
        return bv(d, k)
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for j in k:
            if any(e & w <= j for e in d[j][:8]):
                break
        else:
            exec(bg, globals())
            g = bx(d, k)
            if g is not None:
                return g
    g = {}
    K = [0] * len(d)
    if 2 <= len(k) <= 8 and all(len(o) >= 128 for o in k.values()):
        z = min(k)
        if bH(d, k, z):
            exec(bk, globals())
            return br(d, k, z, g, K)

    for a, o in k.items():
        c = g[a] = [u] * len(d)
        Q = d[a]
        if (o and len(k) == 1 and len(Q) >= bK
                and sum(not d[e & w] for e in Q) * 2 >= len(Q)):
            exec(bh, globals())
            bD(d, a, o, c)
        elif len(d) >= 4096 and len(Q) < 64 and 3 * len(o) >= len(d):
            if "aU" not in globals():
                exec(bc, globals())
            aU(d, a, c)
        else:
            at(d, a, o, c, 0, K)
    return g
'''

def bq(d, v, E, ab, h, ae):
    Z = J if h is None else 0
    if len(ab) <= 8:
        if len(ab) == 1:
            a = next(iter(ab))
            o = set(E)
            o.discard(a)
            k = {a: o}
        else:
            k = {a: set() for a in ab}
            for a, b in zip(v, E):
                if a != b:
                    k[a].add(b)

        if h is not None:
            g = bJ(d, k, h)
        elif ae == 1:
            g = aE(d, k)
            Z = 0
        else:
            exec(be, globals())
            g = bu(d, k, ae == 2)
        if len(g) == 1:
            c = next(iter(g.values()))
            return [-1 if (D := c[b]) == u else D >> Z
                    for b in E]
        return [-1 if (D := g[a][b]) == u else D >> Z
                for a, b in zip(v, E)]

    exec(bj, globals())
    return bp(d, v, E, h, Z)


bj = '''
def bp(d, v, E, h, Z):
    L = [-1] * len(v)
    k = {}
    for ax, (a, b) in enumerate(zip(v, E)):
        if a == b:
            L[ax] = 0
        else:
            k.setdefault(a, []).append((b, ax))

    c = [u] * len(d)
    K = [0] * len(d) if h is None else None
    H = 0
    for a, o in k.items():
        x = {b for b, _ in o}
        # Labels from earlier searches lie above the current distance window.
        H -= u
        if h is None:
            at(d, a, x, c, H, K)
        else:
            aV(d, a, x, c, H, h)
        az = H + u
        for b, ax in o:
            D = c[b]
            if D < az:
                L[ax] = (D - H) >> Z
    return L
'''


def bF(d, q, v, E, h, ae):
    ab = set(v)
    if h is None and q >= 1024 and len(ab) * 4 >= len(d):
        exec(bd, globals())
        N = aB(d)
        if N is not None:
            return bo(N, v, E)
    return bq(d, v, E, ab, h, ae)


def bb(R, aj):
    with open(R, "wb") as O:
        O.write(aj)


def B():
    global J, w, u, heapify, heappop, heappush
    if len(sys.argv) > 1:
        aL, aG = sys.argv[1:]
    else:
        aF, = posix.listdir("/input")
        aL = "/input/" + aF
        aG = "/output/" + aF[:-3] + ".out"

    with open(aL, "rb") as aK:
        n, m, q = map(int, aK.readline().split())
        V = aK.read()
    if not m:
        ag = iter(V.split())
        aj = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(ag, ag)])
        bb(aG, aj)
        posix._exit(0)

    import gc

    gc.disable()
    J = (n - 1).bit_length()
    w = (1 << J) - 1
    u = 10**18 << J

    Y = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and V.endswith(b"\n") and (
            (X := len(set(V[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(V[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and X <= 62
            and len(set(V[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        Y = V.rsplit(b"\n", q + 1)
        V = Y.pop(0)
        Y.pop()
        ba = dict.fromkeys(Y)

    ac = 3 * m
    if Y is None:
        C = V.split(None, ac)
        an = C.pop().split()
    else:
        C = V.split()
        an = b" ".join(ba).split()
    del V

    v = None
    if Y is None and q >= 8192:
        a = an[0]
        if a == an[-2] and an[::2].count(a) == q:
            v = [int(a)] * q
            E = list(map(int, an[1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    aw = C[2]
    h = None
    if aw == C[3 * (m // 2) + 2] == C[ac - 1]:
        ap = C[2:ac:3]
        if ap.count(aw) == m:
            h = int(aw)
        del ap
    # This sample selects a strategy. The heap also handles every larger weight.
    if h is not None:
        exec(bm, globals())
    else:
        from _heapq import heapify, heappop, heappush
    am = (h is None and m >= 1024 and
             sum(y not in (b"0", b"1", b"2")
                 for y in C[2:ac:3 * (m // 16)]) <= 1)
    ae = int(am)
    if (h is None and not am and 3 * n <= m <= 5 * n
            and all(len(y) <= 5
                    for y in C[2:ac:3 * max(1, m // 24)])):
        ae = 2
    aC = len(aw) <= 9 and len(C[ac - 1]) <= 9
    if h is not None:
        del C[2:ac:3]
    d = bt(n, map(int, C), h is not None, aC)
    if v is None:
        aA = list(map(int, an))
        v = aA[::2]
        E = aA[1::2]
    L = bF(d, q, v, E, h, ae)
    if Y is None and len(L) >= 8192:
        aj = (b"%d" + b"\n%d" * (len(L) - 1)) % tuple(L)
    else:
        O = map(str, L)
        if Y is not None:
            bC = dict(zip(ba, O))
            O = map(bC.__getitem__, Y)
        aj = "\n".join(O).encode()
    bb(aG, aj)
    posix._exit(0)


if __name__ == "__main__":
    B()

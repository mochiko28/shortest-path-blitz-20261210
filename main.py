import posix
import sys

def bq(n, m, Q, aa, aA):
    d = [[] for _ in range(n)]
    T = islice(Q, (2 if aa else 3) * m)
    if aa:
        for a, b in zip(T, T):
            d[a].append(b)
    elif aA:
        by = 1 << I
        for a, b, h in zip(T, T, T):
            d[a].append(h * by + b)
    else:
        for a, b, h in zip(T, T, T):
            d[a].append((h << I) | b)
    return d


bb = '''
def az(d):
    N = [u] * len(d)
    for a, R in enumerate(d):
        U = -1
        M = u
        for e in R:
            b = e & w
            if b == a:
                continue
            if U != -1 and U != b:
                return None
            U = b
            if e < M:
                M = e
        N[a] = M

    # Each exit must end at a sink or lead straight back to the source.
    for a, e in enumerate(N):
        if e != u:
            aP = N[e & w]
            if aP != u and (aP & w) != a:
                return None
    return N


def bl(N, v, E):
    L = []
    for a, b in zip(v, E):
        e = N[a]
        if a == b:
            L.append(0)
        elif e != u and (e & w) == b:
            L.append(e >> I)
        else:
            L.append(-1)
    return L
'''


bj = '''
def aT(d, a, x, c, G, h):
    c[a] = G
    if not x or not d[a]:
        return

    ay = G + u
    if h == 0:
        aG = [a]
        while aG and x:
            j = aG.pop()
            x.discard(j)
            if not x:
                break
            for b in d[j]:
                if c[b] >= ay:
                    c[b] = G
                    aG.append(b)
    else:
        al = [a]
        aM = G + h
        while al and x:
            aN = []
            for j in al:
                x.discard(j)
                if not x:
                    break
                for b in d[j]:
                    if c[b] >= ay:
                        c[b] = aM
                        aN.append(b)
            al = aN
            aM += h


def bG(d, k, h):
    g = {}
    for a, o in k.items():
        c = g[a] = [u] * len(d)
        aT(d, a, o, c, 0, h)
    return g
'''


def aU(R, a):
    M = {}
    for e in R:
        b = e & w
        if b != a and e < M.get(b, u):
            M[b] = e
    return M.values()


def ar(d, a, x, c, G, K):
    F = w
    D = G + a
    c[a] = D
    if not x or not d[a]:
        return

    aX = a + 1
    H = len(x)
    for b in x:
        K[b] = aX

    R = d[a]
    if len(R) >= 64:
        f = [G + e for e in aU(R, a)]
        for p in f:
            c[p & F] = p
        heapify(f)
    else:
        f = [D]

    while f:
        p = heappop(f)
        j = p & F
        if p != c[j]:
            continue
        if K[j] == aX:
            H -= 1
            if not H:
                break
        l = p - j
        for e in d[j]:
            b = e & F
            r = l + e
            if r < c[b]:
                c[b] = r
                heappush(f, r)


be = '''
def bA(d, a, x, c):
    aB = {b for b in x if not d[b]}
    x.difference_update(aB)
    c[a] = a
    f = []
    for p in aU(d[a], a):
        b = p & w
        c[b] = p
        if d[b]:
            f.append(p)
    heapify(f)

    ax = None
    while f:
        if not x and ax is None:
            ax = max((c[b] >> I for b in aB), default=0)
        p = heappop(f)
        if ax is not None and p >> I >= ax:
            break
        j = p & w
        if p != c[j]:
            continue
        x.discard(j)
        if not x and not aB:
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


def bE(d, k, y):
    H = set(k)
    H.remove(y)
    aV = {y}
    V = [y]
    ap = 32
    for j in V:
        for e in d[j]:
            if not ap:
                return False
            ap -= 1
            b = e & w
            if b not in aV:
                aV.add(b)
                H.discard(b)
                if not H:
                    return True
                V.append(b)
    return False


bh = '''
def bB(d, y, bD):
    c = [u] * len(d)
    ah = [0] * len(d)
    c[y] = y
    f = [y]
    while f:
        p = heappop(f)
        j = p & w
        if p != c[j]:
            continue
        l = p ^ j
        F = ah[j] | bD.get(j, 0)
        ah[j] = F
        for e in d[j]:
            b = e & w
            r = l + e
            if r < c[b]:
                c[b] = r
                ah[b] = F
                heappush(f, r)
    return c, ah


def bo(d, k, y, g, K):
    W = {a: 1 << i for i, a in enumerate(k) if a != y}
    aF, ah = bB(d, y, W)
    g[y] = aF
    del k[y]
    for a, o in k.items():
        c = [u] * len(d)
        P = W[a]
        aH = {b for b in o if ah[b] & P}
        ar(d, a, o - aH, c, 0, K)
        # A suffix of a shortest path is itself shortest.
        G = aF[a] & ~w
        for b in aH:
            c[b] = aF[b] - G
        g[a] = c
    return g
'''


bd = '''
def bu(d, k):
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


bf = '''
def bk(d, k):
    g = {}
    W = I
    F = w
    for a, o in k.items():
        c = g[a] = [u] * len(d)
        c[a] = 0
        H = len(o)
        if not H:
            continue
        K = bytearray(len(d))
        for b in o:
            K[b] = 1
        ab = ([a], [], [])
        ak = []
        l = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while H:
            ai, aW, aL = ab
            while ak and ak[0] >> W <= l:
                ai.append(heappop(ak) & F)
            for j in ai:
                if c[j] != l:
                    continue
                if K[j]:
                    H -= 1
                    if not H:
                        break
                for e in d[j]:
                    b = e & F
                    h = e >> W
                    r = l + h
                    if r < c[b]:
                        c[b] = r
                        if h <= 2:
                            ab[h].append(b)
                        else:
                            heappush(ak, (r << W) | b)
            ai.clear()
            if aW or aL:
                ab = (aW, aL, ai)
                l += 1
            elif ak:
                l = ak[0] >> W
            else:
                break
    return g
'''


def aC(d, k):
    exec(bf, globals())
    return bk(d, k)


bi = '''
def bp(d, aq, a, b):
    bv = (d, aq)
    au = ([u] * len(d), [u] * len(d))
    au[0][a] = a
    au[1][b] = b
    ae = ([a], [b])
    M = u
    ap = 1024
    while ae[0] and ae[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((ae[0][0] >> I) + (ae[1][0] >> I)
                >= M >> I):
            return M
        at = len(ae[0]) > len(ae[1])
        f = ae[at]
        c = au[at]
        bx = au[not at]
        p = heappop(f)
        j = p & w
        if p != c[j]:
            continue
        ap -= 1
        if not ap:
            return None
        l = p - j
        for e in bv[at][j]:
            U = e & w
            r = l + e
            if r < c[U]:
                c[U] = r
                heappush(f, r)
                aQ = bx[U]
                if aQ != u:
                    aK = r + aQ - 2 * U
                    if aK < M:
                        M = aK
    return M


def bF(d, k):
    # Nearby targets often settle before building a reverse graph would pay off.
    aO = 0
    for a, o in k.items():
        bw = {e & w for e in d[a]}
        aO += len(o - bw)
    if aO < 8:
        return None

    aq = [[] for _ in d]
    for a, an in enumerate(d):
        for e in an:
            b = e & w
            aq[b].append(e - b + a)

    g = {}
    K = [0] * len(d)
    for a, o in k.items():
        c = g[a] = [u] * len(d)
        c[a] = a
        for b in o:
            z = bp(d, aq, a, b)
            if z is None:
                c = g[a] = [u] * len(d)
                ar(d, a, o, c, 0, K)
                break
            if z != u:
                c[b] = z + b
    return g
'''


bc = '''
def bs(d, k):
    g = {}
    # Drain every improvement in a 256-distance block before advancing.
    Z = I + 8
    F = w
    for a, o in k.items():
        c = g[a] = [u] * len(d)
        c[a] = a
        if not o:
            continue
        x = bytearray(len(d))
        for b in o:
            x[b] = 1
        H = len(o)
        ab = [[] for _ in range(512)]
        ab[0].append(a)
        aR = False
        for an in ab:
            for p in an:
                j = p & F
                if p != c[j]:
                    continue
                if x[j]:
                    x[j] = 0
                    H -= 1
                l = p - j
                for e in d[j]:
                    b = e & F
                    r = l + e
                    if r < c[b]:
                        A = r >> Z
                        if A < 512:
                            c[b] = r
                            ab[A].append(r)
                        else:
                            aR = True
            if not H:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if aR and H:
            c = g[a] = [u] * len(d)
            ar(d, a, o, c, 0, [0] * len(d))
    return g
'''


ba = '''
def aS(d, a, c):
    F = w
    c[a] = a
    f = [a]
    while f:
        p = heappop(f)
        j = p & F
        if p != c[j]:
            continue
        l = p - j
        for e in d[j]:
            b = e & F
            r = l + e
            if r < c[b]:
                c[b] = r
                heappush(f, r)
'''


def br(d, k, bt):
    bH = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(k) <= 8
            and 8 <= sum(map(len, k.values())) <= 64):
        exec(bi, globals())
        g = bF(d, k)
        if g is not None:
            return g
    if bt and all(len(o) >= 128 for o in k.values()):
        exec(bc, globals())
        return bs(d, k)
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for j in k:
            if any(e & w <= j for e in d[j][:8]):
                break
        else:
            exec(bd, globals())
            g = bu(d, k)
            if g is not None:
                return g
    g = {}
    K = [0] * len(d)
    if 2 <= len(k) <= 8 and all(len(o) >= 128 for o in k.values()):
        y = min(k)
        if bE(d, k, y):
            exec(bh, globals())
            return bo(d, k, y, g, K)

    for a, o in k.items():
        c = g[a] = [u] * len(d)
        R = d[a]
        if (o and len(k) == 1 and len(R) >= bH
                and sum(not d[e & w] for e in R) * 2 >= len(R)):
            exec(be, globals())
            bA(d, a, o, c)
        elif len(d) >= 4096 and len(R) < 64 and 3 * len(o) >= len(d):
            if "aS" not in globals():
                exec(ba, globals())
            aS(d, a, c)
        else:
            ar(d, a, o, c, 0, K)
    return g


def bn(d, v, E, ac, h, ag):
    Z = I if h is None else 0
    if len(ac) <= 8:
        if len(ac) == 1:
            a = next(iter(ac))
            o = set(E)
            o.discard(a)
            k = {a: o}
        else:
            k = {a: set() for a in ac}
            for a, b in zip(v, E):
                if a != b:
                    k[a].add(b)

        if h is not None:
            g = bG(d, k, h)
        elif ag == 1:
            g = aC(d, k)
            Z = 0
        else:
            g = br(d, k, ag == 2)
        if len(g) == 1:
            c = next(iter(g.values()))
            return [-1 if c[b] == u else c[b] >> Z
                    for b in E]
        return [-1 if g[a][b] == u else g[a][b] >> Z
                for a, b in zip(v, E)]

    exec(bg, globals())
    return bm(d, v, E, h, Z)


bg = '''
def bm(d, v, E, h, Z):
    L = [-1] * len(v)
    k = {}
    for aw, (a, b) in enumerate(zip(v, E)):
        if a == b:
            L[aw] = 0
        else:
            k.setdefault(a, []).append((b, aw))

    c = [u] * len(d)
    K = [0] * len(d) if h is None else None
    G = 0
    for a, o in k.items():
        x = {b for b, _ in o}
        # Labels from earlier searches lie above the current distance window.
        G -= u
        if h is None:
            ar(d, a, x, c, G, K)
        else:
            aT(d, a, x, c, G, h)
        ay = G + u
        for b, aw in o:
            z = c[b]
            if z < ay:
                L[aw] = (z - G) >> Z
    return L
'''


def bC(d, q, v, E, h, ag):
    ac = set(v)
    if h is None and q >= 1024 and len(ac) * 4 >= len(d):
        exec(bb, globals())
        N = az(d)
        if N is not None:
            return bl(N, v, E)
    return bn(d, v, E, ac, h, ag)


def aZ(S, aj):
    with open(S, "wb") as O:
        O.write(aj)


def B():
    global I, w, u, heapify, heappop, heappush, islice
    if len(sys.argv) > 1:
        aJ, aE = sys.argv[1:]
    else:
        aD, = posix.listdir("/input")
        aJ = "/input/" + aD
        aE = "/output/" + aD[:-3] + ".out"

    with open(aJ, "rb") as aI:
        n, m, q = map(int, aI.readline().split())
        af = aI.read()
    if not m:
        Q = iter(af.split())
        aj = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(Q, Q)])
        aZ(aE, aj)
        posix._exit(0)

    import gc
    from itertools import islice

    gc.disable()
    I = (n - 1).bit_length()
    w = (1 << I) - 1
    u = 10**18 << I

    Y = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and (
            len(set(af[-780:].rsplit(b"\n", 65)[1:-1])) <= 32
            or q >= 16384 and len(set(af[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64):
        Y = af.rsplit(b"\n", q + 1)
        af = Y.pop(0)
        Y.pop()
        aY = dict.fromkeys(Y)

    J = af.split()
    del af
    X = 3 * m
    ad = None
    v = None
    if Y is not None:
        ad = list(map(int, b" ".join(aY).split()))
    elif q >= 8192:
        a = J[X]
        if a == J[-2] and J[X::2].count(a) == q:
            v = [int(a)] * q
            E = list(map(int, J[X + 1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    av = J[2]
    h = None
    if av == J[3 * (m // 2) + 2] == J[X - 1]:
        ao = J[2:X:3]
        if ao.count(av) == m:
            h = int(av)
        del ao
    # This sample selects a strategy. The heap also handles every larger weight.
    if h is not None:
        exec(bj, globals())
    else:
        from _heapq import heapify, heappop, heappush
    am = (h is None and m >= 1024 and
             sum(C not in (b"0", b"1", b"2")
                 for C in J[2:X:3 * (m // 16)]) <= 1)
    ag = int(am)
    if (h is None and not am and 3 * n <= m <= 5 * n
            and all(len(C) <= 5
                    for C in J[2:X:3 * max(1, m // 24)])):
        ag = 2
    aA = len(av) <= 9 and len(J[X - 1]) <= 9
    if h is not None:
        del J[2:X:3]
    # Retain the split tokens until the immediate process exit.
    Q = map(int, J)
    d = bq(n, m, Q, h is not None, aA)
    if v is None:
        if ad is None:
            ad = list(Q)
        v = ad[::2]
        E = ad[1::2]
    L = bC(d, q, v, E, h, ag)
    if Y is None and len(L) >= 8192:
        aj = (b"%d" + b"\n%d" * (len(L) - 1)) % tuple(L)
    else:
        O = map(str, L)
        if Y is not None:
            bz = dict(zip(aY, O))
            O = map(bz.__getitem__, Y)
        aj = "\n".join(O).encode()
    aZ(aE, aj)
    posix._exit(0)


if __name__ == "__main__":
    B()

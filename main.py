import posix
import sys

def bT(n, aa, ar, aT):
    d = [[] for _ in range(n)]
    if ar:
        for b, a in zip(aa, aa):
            d[b].append(a)
    elif aT:
        ce = 1 << M
        for b, a, l in zip(aa, aa, aa):
            d[b].append(l * ce + a)
    else:
        for b, a, l in zip(aa, aa, aa):
            d[b].append((l << M) | a)
    return d


by = '''
def aS(d):
    T = [x] * len(d)
    for b, C in enumerate(d):
        ac = -1
        R = x
        for e in C:
            a = e & z
            if a == b:
                continue
            if ac != -1 and ac != a:
                return None
            ac = a
            if e < R:
                R = e
        T[b] = R

    # Each exit must end at a sink or lead straight back to the source.
    for b, e in enumerate(T):
        if e != x:
            az = T[e & z]
            if az != x and (az & z) != b:
                return None
    return T


def bN(T, v, G):
    K = []
    for b, a in zip(v, G):
        e = T[b]
        if b == a:
            K.append(0)
        elif e != x and (e & z) == a:
            K.append(e >> M)
        else:
            K.append(-1)
    return K
'''


bL = '''
def br(d, b, A, c, L, l):
    c[b] = L
    if not A or not d[b]:
        return

    aG = L + x
    if l == 0:
        bb = [b]
        while bb:
            g = bb.pop()
            A.discard(g)
            if not A:
                break
            for a in d[g]:
                if c[a] >= aG:
                    c[a] = L
                    bb.append(a)
    else:
        if not L and l >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            aL = [b]
            bf = 0
            be = 127
            for ab, g in enumerate(aL):
                aQ = c[g] + l
                for a in d[g]:
                    if c[a] >= aG:
                        c[a] = aQ
                        aL.append(a)
                if ab == be:
                    A.difference_update(aL[bf:])
                    if not A:
                        return
                    bf = len(aL)
                    be += 128
            return
        ao = [b]
        aQ = L + l
        while ao and A:
            bl = []
            for g in ao:
                A.discard(g)
                if not A:
                    break
                for a in d[g]:
                    if c[a] >= aG:
                        c[a] = aQ
                        bl.append(a)
            ao = bl
            aQ += l


def cn(d, k, l):
    j = {}
    for b, r in k.items():
        c = j[b] = [x] * len(d)
        br(d, b, r, c, 0, l)
    return j
'''


at = '''
def bs(C, b):
    R = {}
    for e in C:
        a = e & z
        if a != b and e < R.get(a, x):
            R[a] = e
    return R.values()


def aI(d, b, A, c, L, Q, ci=True):
    w = z
    B = L + b
    c[b] = B
    if not A or not d[b]:
        return

    bc = b + 1
    N = len(A)
    for a in A:
        Q[a] = bc

    C = d[b]
    if not L and len(C) >= max(64, len(d) // 4):
        # A fresh distance array can record the best seed for each target.
        X = x
        bt = []
        for o in C:
            a = o & w
            bo = c[a]
            if o < bo:
                if bo is X:
                    bt.append(a)
                c[a] = o
        f = [c[a] for a in bt]
        heapify(f)
    elif len(C) >= 64:
        f = [L + e for e in bs(C, b)]
        for o in f:
            c[o & w] = o
        heapify(f)
    else:
        f = [B]

    while f:
        o = heappop(f)
        g = o & w
        if o != c[g]:
            continue
        if Q[g] == bc:
            N -= 1
            if not N:
                break
        p = o - g
        for e in d[g]:
            a = e & w
            u = p + e
            if u < c[a]:
                c[a] = u
                if ci:
                    az = d[a]
                    if len(az) <= 1 and Q[a] != bc:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not az:
                            continue
                        bh, = az
                        u += bh - a
                        a = bh & w
                        if u >= c[a]:
                            continue
                        c[a] = u
                heappush(f, u)
'''


bE = '''
def cg(d, b, A, c):
    aP = {a for a in A if not d[a]}
    A.difference_update(aP)
    c[b] = b
    f = []
    w = z
    C = d[b]
    if len(C) >= len(d) // 2:
        X = x
        for o in C:
            a = o & w
            if o < c[a]:
                c[a] = o
        for a, O in enumerate(d):
            if not O or a == b or c[a] == X:
                continue
            # A return to the source cannot improve any label.
            for e in O:
                if (e & w) != b:
                    f.append(c[a])
                    break
    else:
        for o in bs(C, b):
            a = o & w
            c[a] = o
            if d[a]:
                f.append(o)
    heapify(f)

    aO = None
    while f:
        if not A and aO is None:
            aO = max((c[a] >> M for a in aP), default=0)
        o = heappop(f)
        if aO is not None and o >> M >= aO:
            break
        g = o & z
        if o != c[g]:
            continue
        A.discard(g)
        if not A and not aP:
            break
        p = o ^ g
        for e in d[g]:
            a = e & z
            u = p + e
            if u < c[a]:
                c[a] = u
                if d[a]:
                    heappush(f, u)
'''




bI = '''
def ch(d, H, ck):
    c = [x] * len(d)
    au = [0] * len(d)
    c[H] = H
    f = [H]
    while f:
        o = heappop(f)
        g = o & z
        if o != c[g]:
            continue
        p = o ^ g
        w = au[g] | ck.get(g, 0)
        au[g] = w
        for e in d[g]:
            a = e & z
            u = p + e
            if u < c[a]:
                c[a] = u
                au[a] = w
                heappush(f, u)
    return c, au


def bQ(d, k, H, j, Q):
    Y = {b: 1 << i for i, b in enumerate(k) if b != H}
    aY, au = ch(d, H, Y)
    j[H] = aY
    del k[H]
    for b, r in k.items():
        c = [x] * len(d)
        S = Y[b]
        bd = {a for a in r if au[a] & S}
        aI(d, b, r - bd, c, 0, Q)
        # A suffix of a shortest path is itself shortest.
        L = aY[b] & ~z
        for a in bd:
            c[a] = aY[a] - L
        j[b] = c
    return j
'''


bD = '''
def bZ(d, k):
    w = z
    X = x
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & w) <= b:
                return None

    j = {}
    for b, r in k.items():
        c = j[b] = [X] * len(d)
        c[b] = b
        D = max(r, default=b)
        if D <= b or not d[b]:
            continue
        B = D
        for e in d[b]:
            a = e & w
            if e < c[a]:
                c[a] = e
                if a < B:
                    B = a
        for g in range(B, D):
            o = c[g]
            if o != X:
                p = o - g
                for e in d[g]:
                    a = e & w
                    u = p + e
                    if u < c[a]:
                        c[a] = u
    return j
'''


bC = '''
def ca(d, k):
    w = z
    X = x
    D = 1 + max(max(r, default=b) for b, r in k.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for g in range(D, len(d)):
        for e in d[g]:
            if e & w < D:
                return None
    j = {}
    for b, r in k.items():
        c = j[b] = [X] * len(d)
        c[b] = b
        if b >= D or not r:
            continue
        B = D
        for e in d[b]:
            a = e & w
            if a <= b:
                return None
            if e < c[a]:
                c[a] = e
                if a < B:
                    B = a
        for g in range(B, D):
            o = c[g]
            if o != X:
                p = o - g
                for e in d[g]:
                    a = e & w
                    if a <= g:
                        return None
                    u = p + e
                    if u < c[a]:
                        c[a] = u
    return j

'''


bF = '''
def bM(d, k):
    j = {}
    Y = M
    w = z
    for b, r in k.items():
        c = j[b] = [x] * len(d)
        c[b] = 0
        N = len(r)
        if not N:
            continue
        Q = bytearray(len(d))
        for a in r:
            Q[a] = 1
        av = ([b], [], [])
        ax = []
        p = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while N:
            am, ba, aU = av
            bX = (am.append, ba.append, aU.append)
            while ax and ax[0] >> Y <= p:
                am.append(heappop(ax) & w)
            for g in am:
                if c[g] != p:
                    continue
                if Q[g]:
                    N -= 1
                    if not N:
                        break
                for e in d[g]:
                    a = e & w
                    l = e >> Y
                    u = p + l
                    if u < c[a]:
                        c[a] = u
                        try:
                            bX[l](a)
                        except IndexError:
                            heappush(ax, (u << Y) | a)
            am.clear()
            if ba or aU:
                av = (ba, aU, am)
                p += 1
            elif ax:
                p = ax[0] >> Y
            else:
                break
    return j
'''


def aV(d, k):
    exec(bF, globals())
    return bM(d, k)


bK = '''
def bS(d, aH, b, a):
    cb = (d, aH)
    aM = ([x] * len(d), [x] * len(d))
    aM[0][b] = b
    aM[1][a] = a
    ap = ([b], [a])
    R = x
    ah = 1024
    while ap[0] and ap[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((ap[0][0] >> M) + (ap[1][0] >> M)
                >= R >> M):
            return R
        aJ = len(ap[0]) > len(ap[1])
        f = ap[aJ]
        c = aM[aJ]
        cd = aM[not aJ]
        o = heappop(f)
        g = o & z
        if o != c[g]:
            continue
        ah -= 1
        if not ah:
            return None
        p = o - g
        for e in cb[aJ][g]:
            ac = e & z
            u = p + e
            if u < c[ac]:
                c[ac] = u
                heappush(f, u)
                bn = cd[ac]
                if bn != x:
                    bk = u + bn - 2 * ac
                    if bk < R:
                        R = bk
    return R


def cm(d, k):
    # Nearby targets often settle before building a reverse graph would pay off.
    bm = 0
    for b, r in k.items():
        cc = {e & z for e in d[b]}
        bm += len(r - cc)
    if bm < 8:
        return None

    aH = [[] for _ in d]
    for b, O in enumerate(d):
        for e in O:
            a = e & z
            aH[a].append(e - a + b)

    j = {}
    Q = [0] * len(d)
    aE = False
    for b, r in k.items():
        c = j[b] = [x] * len(d)
        c[b] = b
        for a in r:
            F = bS(d, aH, b, a)
            if F is None:
                if not aE:
                    exec(at, globals())
                    aE = True
                c = j[b] = [x] * len(d)
                aI(d, b, r, c, 0, Q)
                break
            if F != x:
                c[a] = F + a
    return j
'''


bB = '''
def bW(d, k):
    j = {}
    # Drain every improvement in a 128-distance block before advancing.
    aj = M + 7
    w = z
    bU = 1 << (M + 17)
    aE = False
    for b, r in k.items():
        c = j[b] = [bU] * len(d)
        c[b] = b
        if not r:
            continue
        A = bytearray(len(d))
        for a in r:
            A[a] = 1
        N = len(r)
        av = [[] for _ in range(1024)]
        av[0].append(b)
        for O in av:
            for o in O:
                g = o & w
                if o != c[g]:
                    continue
                if A[g]:
                    A[g] = 0
                    N -= 1
                p = o - g
                for e in d[g]:
                    a = e & w
                    u = p + e
                    if u < c[a]:
                        c[a] = u
                        av[u >> aj].append(u)
            if not N:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if N:
            if not aE:
                exec(at, globals())
                aE = True
            c = j[b] = [x] * len(d)
            aI(d, b, r, c, 0, [0] * len(d))
    return j
'''


bx = '''
def bq(d, b, c):
    w = z
    bp = d.copy()
    c[b] = b
    f = [b]
    while f:
        o = heappop(f)
        g = o & w
        C = bp[g]
        if not C:
            continue
        bp[g] = None
        p = o - g
        for e in C:
            a = e & w
            u = p + e
            if u < c[a]:
                c[a] = u
                heappush(f, u)
'''


bA = '''
def cl(d, k, H):
    N = set(k)
    N.remove(H)
    P = {H}
    V = [H]
    ah = 32
    for g in V:
        for e in d[g]:
            if not ah:
                return False
            ah -= 1
            a = e & z
            if a not in P:
                P.add(a)
                N.discard(a)
                if not N:
                    return True
                V.append(a)
    return False


def bV(d, k, bg):
    bv = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(k) <= 8
            and 8 <= sum(map(len, k.values())) <= 64):
        exec(bK, globals())
        j = cm(d, k)
        if j is not None:
            return j
    if bg and all(len(r) >= 128 for r in k.values()):
        exec(bB, globals())
        return bW(d, k)
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for g in k:
            if any(e & z <= g for e in d[g][:8]):
                break
        else:
            if (len(k) > 1
                    and any(len(d[b]) >= bv for b in k)
                    and all(len(r) >= 128 for r in k.values())):
                exec(bC, globals())
                j = ca(d, k)
            else:
                exec(bD, globals())
                j = bZ(d, k)
            if j is not None:
                return j
    exec(at, globals())
    j = {}
    Q = [0] * len(d)
    if 2 <= len(k) <= 8 and all(len(r) >= 128 for r in k.values()):
        H = min(k)
        if cl(d, k, H):
            exec(bI, globals())
            return bQ(d, k, H, j, Q)

    aK = len(d) >= 4096 and len(k) >= 3 and all(len(d[b]) < 64 for b in k)
    for b, r in k.items():
        c = j[b] = [x] * len(d)
        C = d[b]
        if (r and len(k) == 1 and len(C) >= bv
                and sum(not d[e & z] for e in C) * 2 >= len(C)):
            exec(bE, globals())
            cg(d, b, r, c)
        elif (len(d) >= 4096 and len(C) < 64
              and (3 * len(r) >= len(d)
                   or aK and 5 * len(r) >= len(d))):
            if "bq" not in globals():
                exec(bx, globals())
            bq(d, b, c)
        else:
            aI(d, b, r, c, 0, Q, not bg)
    return j
'''

bG = '''
def bO(d, v, G, l, aj):
    K = [-1] * len(v)
    k = {}
    for ab, (b, a) in enumerate(zip(v, G)):
        if b == a:
            K[ab] = 0
        else:
            k.setdefault(b, []).append((a, ab))

    if l is None and len(d) >= 8192 and len(k) >= 64 and len(v) <= 4096:
        aZ = range(0, len(v), max(1, len(v) // 16))
        if sum(abs(v[i] - G[i]) > 256 for i in aZ) * 2 >= len(aZ):
            exec(bz, globals())
            bY(d, k)

    c = [x] * len(d)
    Q = [0] * len(d) if l is None else None
    L = 0
    for b, r in k.items():
        A = {a for a, _ in r}
        # Labels from earlier searches lie above the current distance window.
        L -= x
        if l is None:
            aI(d, b, A, c, L, Q)
        else:
            br(d, b, A, c, L, l)
        aG = L + x
        for a, ab in r:
            F = c[a]
            if F < aG:
                K[ab] = (F - L) >> aj
    return K
'''


bz = '''
def bY(d, k):
    w = z
    for g in range(0, len(d), max(1, len(d) // 32)):
        if any(abs((e & w) - g) > 256 for e in d[g]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    af = []
    ak = h = 0
    for g, O in enumerate(d):
        for e in O:
            a = e & w
            if a > h:
                h = a
            elif a < ak:
                while af and af[-1] > a:
                    af.pop()
                ak = af[-1] if af else 0
        if g == h:
            ak = h = g + 1
            af.append(ak)
    if len(af) == 1:
        return
    aD = [0] * len(d)
    for ab, D in enumerate(af):
        ak = af[ab - 1] if ab else 0
        aD[ak:D] = [ab] * (D - ak)
    for b, r in list(k.items()):
        aF = [(a, y) for a, y in r
                 if aD[a] == aD[b]]
        if aF:
            k[b] = aF
        else:
            del k[b]

'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
bH = '''
def bP(d, v, G, ai, l, aq):
    aj = M if l is None else 0
    if l is None and len(ai) > 8:
        exec(at, globals())
    if len(ai) <= 8:
        if len(ai) == 1:
            b = next(iter(ai))
            r = set(G)
            r.discard(b)
            k = {b: r}
        else:
            k = {b: set() for b in ai}
            for b, a in zip(v, G):
                if b != a:
                    k[b].add(a)

        if l is not None:
            j = cn(d, k, l)
        elif aq == 1:
            j = aV(d, k)
            aj = 0
        else:
            exec(bA, globals())
            j = bV(d, k, aq == 2)
        if len(j) == 1:
            c = next(iter(j.values()))
            return [-1 if (F := c[a]) == x else F >> aj
                    for a in G]
        return [-1 if (F := j[b][a]) == x else F >> aj
                for b, a in zip(v, G)]

    exec(bG, globals())
    return bO(d, v, G, l, aj)


def cj(d, q, v, G, l, aq):
    ai = set(v)
    if l is None and q >= 1024 and len(ai) * 4 >= len(d):
        exec(by, globals())
        T = aS(d)
        if T is not None:
            return bN(T, v, G)
    return bP(d, v, G, ai, l, aq)
'''


def bw(W, aw):
    with open(W, "wb") as U:
        U.write(aw)


bJ = '''
def bR(d, v, G):
    j = {}
    w = z
    Y = M
    X = x
    ah = 4096
    for b in set(v):
        c = j[b] = [X] * len(d)
        c[b] = b
        ag = [b]
        for o in ag:
            g = o & w
            if o != c[g]:
                continue
            C = d[g]
            ah -= len(C) + 1
            if ah < 0:
                return None
            p = o - g
            for e in C:
                a = e & w
                u = p + e
                if u < c[a]:
                    c[a] = u
                    ag.append(u)
    return [-1 if (F := j[b][a]) == X else F >> Y
            for b, a in zip(v, G)]
'''


def I():
    global M, z, x, heapify, heappop, heappush
    if len(sys.argv) > 1:
        bj, aX = sys.argv[1:]
    else:
        aW, = posix.listdir("/input")
        bj = "/input/" + aW
        aX = "/output/" + aW[:-3] + ".out"

    with open(bj, "rb") as bi:
        n, m, q = map(int, bi.readline().split())
        ad = bi.read()
    if not m:
        al = iter(ad.split())
        aw = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(al, al)])
        bw(aX, aw)
        posix._exit(0)

    import gc

    gc.disable()
    M = (n - 1).bit_length()
    z = (1 << M) - 1
    x = 10**18 << M

    ae = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and ad.endswith(b"\n") and (
            (Z := len(set(ad[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(ad[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and Z <= 62
            and len(set(ad[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        ae = ad.rsplit(b"\n", q + 1)
        ad = ae.pop(0)
        ae.pop()
        bu = dict.fromkeys(ae)

    an = 3 * m
    if ae is None:
        J = ad.split(None, an)
        aB = J.pop().split()
    else:
        J = ad.split()
        aB = b" ".join(bu).split()
    del ad

    v = None
    if ae is None and q >= 8192:
        b = aB[0]
        if b == aB[-2] and aB[::2].count(b) == q:
            v = [int(b)] * q
            G = list(map(int, aB[1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    aN = J[2]
    l = None
    if aN == J[3 * (m // 2) + 2] == J[an - 1]:
        aC = J[2:an:3]
        if aC.count(aN) == m:
            l = int(aN)
        del aC
    # This sample selects a strategy. The heap also handles every larger weight.
    aR = l is None and n <= 128 and m <= 256 and q <= 128
    if l is not None:
        exec(bL, globals())
    elif not aR:
        from _heapq import heapify, heappop, heappush
    ay = (l is None and m >= 1024 and
             sum(E not in (b"0", b"1", b"2")
                 for E in J[2:an:3 * (m // 16)]) <= 1)
    aq = int(ay)
    if (l is None and not ay and 3 * n <= m <= 5 * n
            and all(len(E) <= 5
                    for E in J[2:an:3 * max(1, m // 24)])):
        aq = 2
    aT = len(aN) <= 9 and len(J[an - 1]) <= 9
    if l is not None:
        del J[2:an:3]
    d = bT(n, map(int, J), l is not None, aT)
    if v is None:
        aA = list(map(int, aB))
        v = aA[::2]
        G = aA[1::2]
    K = None
    if aR:
        exec(bJ, globals())
        K = bR(d, v, G)
        if K is None:
            from _heapq import heapify, heappop, heappush
    if K is None:
        exec(bH, globals())
        K = cj(d, q, v, G, l, aq)
    if ae is None and len(K) >= 8192:
        aw = (b"%d" + b"\n%d" * (len(K) - 1)) % tuple(K)
    else:
        U = map(str, K)
        if ae is not None:
            cf = dict(zip(bu, U))
            U = map(cf.__getitem__, ae)
        aw = "\n".join(U).encode()
    bw(aX, aw)
    posix._exit(0)


if __name__ == "__main__":
    I()

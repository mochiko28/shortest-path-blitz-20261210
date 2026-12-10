import posix
import sys

def bS(n, aa, ar, aS):
    d = [[] for _ in range(n)]
    if ar:
        for b, a in zip(aa, aa):
            d[b].append(a)
    elif aS:
        cd = 1 << M
        for b, a, l in zip(aa, aa, aa):
            d[b].append(l * cd + a)
    else:
        for b, a, l in zip(aa, aa, aa):
            d[b].append((l << M) | a)
    return d


bx = '''
def aR(d):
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
            ay = T[e & z]
            if ay != x and (ay & z) != b:
                return None
    return T


def bM(T, v, G):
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


bK = '''
def bq(d, b, A, c, L, l):
    c[b] = L
    if not A or not d[b]:
        return

    aE = L + x
    if l == 0:
        ba = [b]
        while ba:
            f = ba.pop()
            A.discard(f)
            if not A:
                break
            for a in d[f]:
                if c[a] >= aE:
                    c[a] = L
                    ba.append(a)
    else:
        if not L and l >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            aJ = [b]
            be = 0
            bd = 127
            for ab, f in enumerate(aJ):
                aO = c[f] + l
                for a in d[f]:
                    if c[a] >= aE:
                        c[a] = aO
                        aJ.append(a)
                if ab == bd:
                    A.difference_update(aJ[be:])
                    if not A:
                        return
                    be = len(aJ)
                    bd += 128
            return
        ap = [b]
        aO = L + l
        while ap and A:
            bk = []
            for f in ap:
                A.discard(f)
                if not A:
                    break
                for a in d[f]:
                    if c[a] >= aE:
                        c[a] = aO
                        bk.append(a)
            ap = bk
            aO += l


def cm(d, k, l):
    j = {}
    for b, r in k.items():
        c = j[b] = [x] * len(d)
        bq(d, b, r, c, 0, l)
    return j
'''


aQ = '''
def br(C, b):
    R = {}
    for e in C:
        a = e & z
        if a != b and e < R.get(a, x):
            R[a] = e
    return R.values()


def aG(d, b, A, c, L, Q, ch=True):
    w = z
    B = L + b
    c[b] = B
    if not A or not d[b]:
        return

    bb = b + 1
    N = len(A)
    for a in A:
        Q[a] = bb

    C = d[b]
    if not L and len(C) >= max(64, len(d) // 4):
        # A fresh distance array can record the best seed for each target.
        X = x
        bs = []
        for o in C:
            a = o & w
            bn = c[a]
            if o < bn:
                if bn is X:
                    bs.append(a)
                c[a] = o
        h = [c[a] for a in bs]
        heapify(h)
    elif len(C) >= 64:
        h = [L + e for e in br(C, b)]
        for o in h:
            c[o & w] = o
        heapify(h)
    else:
        h = [B]

    while h:
        o = heappop(h)
        f = o & w
        if o != c[f]:
            continue
        if Q[f] == bb:
            N -= 1
            if not N:
                break
        p = o - f
        for e in d[f]:
            a = e & w
            u = p + e
            if u < c[a]:
                c[a] = u
                if ch:
                    ay = d[a]
                    if len(ay) <= 1 and Q[a] != bb:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not ay:
                            continue
                        bg, = ay
                        u += bg - a
                        a = bg & w
                        if u >= c[a]:
                            continue
                        c[a] = u
                heappush(h, u)
'''


bD = '''
def cf(d, b, A, c):
    aN = {a for a in A if not d[a]}
    A.difference_update(aN)
    c[b] = b
    h = []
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
                    h.append(c[a])
                    break
    else:
        for o in br(C, b):
            a = o & w
            c[a] = o
            if d[a]:
                h.append(o)
    heapify(h)

    aM = None
    while h:
        if not A and aM is None:
            aM = max((c[a] >> M for a in aN), default=0)
        o = heappop(h)
        if aM is not None and o >> M >= aM:
            break
        f = o & z
        if o != c[f]:
            continue
        A.discard(f)
        if not A and not aN:
            break
        p = o ^ f
        for e in d[f]:
            a = e & z
            u = p + e
            if u < c[a]:
                c[a] = u
                if d[a]:
                    heappush(h, u)
'''




bH = '''
def cg(d, H, cj):
    c = [x] * len(d)
    at = [0] * len(d)
    c[H] = H
    h = [H]
    while h:
        o = heappop(h)
        f = o & z
        if o != c[f]:
            continue
        p = o ^ f
        w = at[f] | cj.get(f, 0)
        at[f] = w
        for e in d[f]:
            a = e & z
            u = p + e
            if u < c[a]:
                c[a] = u
                at[a] = w
                heappush(h, u)
    return c, at


def bP(d, k, H, j, Q):
    Y = {b: 1 << i for i, b in enumerate(k) if b != H}
    aX, at = cg(d, H, Y)
    j[H] = aX
    del k[H]
    for b, r in k.items():
        c = [x] * len(d)
        S = Y[b]
        bc = {a for a in r if at[a] & S}
        aG(d, b, r - bc, c, 0, Q)
        # A suffix of a shortest path is itself shortest.
        L = aX[b] & ~z
        for a in bc:
            c[a] = aX[a] - L
        j[b] = c
    return j
'''


bC = '''
def bY(d, k):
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
        for f in range(B, D):
            o = c[f]
            if o != X:
                p = o - f
                for e in d[f]:
                    a = e & w
                    u = p + e
                    if u < c[a]:
                        c[a] = u
    return j
'''


bB = '''
def bZ(d, k):
    w = z
    X = x
    D = 1 + max(max(r, default=b) for b, r in k.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for f in range(D, len(d)):
        for e in d[f]:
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
        for f in range(B, D):
            o = c[f]
            if o != X:
                p = o - f
                for e in d[f]:
                    a = e & w
                    if a <= f:
                        return None
                    u = p + e
                    if u < c[a]:
                        c[a] = u
    return j

'''


bE = '''
def bL(d, k):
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
        au = ([b], [], [])
        aw = []
        p = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while N:
            an, aZ, aT = au
            bW = (an.append, aZ.append, aT.append)
            while aw and aw[0] >> Y <= p:
                an.append(heappop(aw) & w)
            for f in an:
                if c[f] != p:
                    continue
                if Q[f]:
                    N -= 1
                    if not N:
                        break
                for e in d[f]:
                    a = e & w
                    l = e >> Y
                    u = p + l
                    if u < c[a]:
                        c[a] = u
                        try:
                            bW[l](a)
                        except IndexError:
                            heappush(aw, (u << Y) | a)
            an.clear()
            if aZ or aT:
                au = (aZ, aT, an)
                p += 1
            elif aw:
                p = aw[0] >> Y
            else:
                break
    return j
'''


def aU(d, k):
    exec(bE, globals())
    return bL(d, k)


bJ = '''
def bR(d, aF, b, a):
    ca = (d, aF)
    aK = ([x] * len(d), [x] * len(d))
    aK[0][b] = b
    aK[1][a] = a
    aq = ([b], [a])
    R = x
    ah = 1024
    while aq[0] and aq[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((aq[0][0] >> M) + (aq[1][0] >> M)
                >= R >> M):
            return R
        aH = len(aq[0]) > len(aq[1])
        h = aq[aH]
        c = aK[aH]
        cc = aK[not aH]
        o = heappop(h)
        f = o & z
        if o != c[f]:
            continue
        ah -= 1
        if not ah:
            return None
        p = o - f
        for e in ca[aH][f]:
            ac = e & z
            u = p + e
            if u < c[ac]:
                c[ac] = u
                heappush(h, u)
                bm = cc[ac]
                if bm != x:
                    bj = u + bm - 2 * ac
                    if bj < R:
                        R = bj
    return R


def cl(d, k):
    # Nearby targets often settle before building a reverse graph would pay off.
    bl = 0
    for b, r in k.items():
        cb = {e & z for e in d[b]}
        bl += len(r - cb)
    if bl < 8:
        return None

    aF = [[] for _ in d]
    for b, O in enumerate(d):
        for e in O:
            a = e & z
            aF[a].append(e - a + b)

    j = {}
    Q = [0] * len(d)
    for b, r in k.items():
        c = j[b] = [x] * len(d)
        c[b] = b
        for a in r:
            F = bR(d, aF, b, a)
            if F is None:
                c = j[b] = [x] * len(d)
                aG(d, b, r, c, 0, Q)
                break
            if F != x:
                c[a] = F + a
    return j
'''


bA = '''
def bV(d, k):
    j = {}
    # Drain every improvement in a 128-distance block before advancing.
    ak = M + 7
    w = z
    bT = 1 << (M + 17)
    for b, r in k.items():
        c = j[b] = [bT] * len(d)
        c[b] = b
        if not r:
            continue
        A = bytearray(len(d))
        for a in r:
            A[a] = 1
        N = len(r)
        au = [[] for _ in range(1024)]
        au[0].append(b)
        for O in au:
            for o in O:
                f = o & w
                if o != c[f]:
                    continue
                if A[f]:
                    A[f] = 0
                    N -= 1
                p = o - f
                for e in d[f]:
                    a = e & w
                    u = p + e
                    if u < c[a]:
                        c[a] = u
                        au[u >> ak].append(u)
            if not N:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if N:
            c = j[b] = [x] * len(d)
            aG(d, b, r, c, 0, [0] * len(d))
    return j
'''


bw = '''
def bp(d, b, c):
    w = z
    bo = d.copy()
    c[b] = b
    h = [b]
    while h:
        o = heappop(h)
        f = o & w
        C = bo[f]
        if not C:
            continue
        bo[f] = None
        p = o - f
        for e in C:
            a = e & w
            u = p + e
            if u < c[a]:
                c[a] = u
                heappush(h, u)
'''


bz = '''
def ck(d, k, H):
    N = set(k)
    N.remove(H)
    P = {H}
    V = [H]
    ah = 32
    for f in V:
        for e in d[f]:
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


def bU(d, k, bf):
    bu = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(k) <= 8
            and 8 <= sum(map(len, k.values())) <= 64):
        exec(bJ, globals())
        j = cl(d, k)
        if j is not None:
            return j
    if bf and all(len(r) >= 128 for r in k.values()):
        exec(bA, globals())
        return bV(d, k)
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for f in k:
            if any(e & z <= f for e in d[f][:8]):
                break
        else:
            if (len(k) > 1
                    and any(len(d[b]) >= bu for b in k)
                    and all(len(r) >= 128 for r in k.values())):
                exec(bB, globals())
                j = bZ(d, k)
            else:
                exec(bC, globals())
                j = bY(d, k)
            if j is not None:
                return j
    j = {}
    Q = [0] * len(d)
    if 2 <= len(k) <= 8 and all(len(r) >= 128 for r in k.values()):
        H = min(k)
        if ck(d, k, H):
            exec(bH, globals())
            return bP(d, k, H, j, Q)

    aI = len(d) >= 4096 and len(k) >= 3 and all(len(d[b]) < 64 for b in k)
    for b, r in k.items():
        c = j[b] = [x] * len(d)
        C = d[b]
        if (r and len(k) == 1 and len(C) >= bu
                and sum(not d[e & z] for e in C) * 2 >= len(C)):
            exec(bD, globals())
            cf(d, b, r, c)
        elif (len(d) >= 4096 and len(C) < 64
              and (3 * len(r) >= len(d)
                   or aI and 5 * len(r) >= len(d))):
            if "bp" not in globals():
                exec(bw, globals())
            bp(d, b, c)
        else:
            aG(d, b, r, c, 0, Q, not bf)
    return j
'''

bF = '''
def bN(d, v, G, l, ak):
    K = [-1] * len(v)
    k = {}
    for ab, (b, a) in enumerate(zip(v, G)):
        if b == a:
            K[ab] = 0
        else:
            k.setdefault(b, []).append((a, ab))

    if l is None and len(d) >= 8192 and len(k) >= 64 and len(v) <= 4096:
        aY = range(0, len(v), max(1, len(v) // 16))
        if sum(abs(v[i] - G[i]) > 256 for i in aY) * 2 >= len(aY):
            exec(by, globals())
            bX(d, k)

    c = [x] * len(d)
    Q = [0] * len(d) if l is None else None
    L = 0
    for b, r in k.items():
        A = {a for a, _ in r}
        # Labels from earlier searches lie above the current distance window.
        L -= x
        if l is None:
            aG(d, b, A, c, L, Q)
        else:
            bq(d, b, A, c, L, l)
        aE = L + x
        for a, ab in r:
            F = c[a]
            if F < aE:
                K[ab] = (F - L) >> ak
    return K
'''


by = '''
def bX(d, k):
    w = z
    for f in range(0, len(d), max(1, len(d) // 32)):
        if any(abs((e & w) - f) > 256 for e in d[f]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    af = []
    al = g = 0
    for f, O in enumerate(d):
        for e in O:
            a = e & w
            if a > g:
                g = a
            elif a < al:
                while af and af[-1] > a:
                    af.pop()
                al = af[-1] if af else 0
        if f == g:
            al = g = f + 1
            af.append(al)
    if len(af) == 1:
        return
    aC = [0] * len(d)
    for ab, D in enumerate(af):
        al = af[ab - 1] if ab else 0
        aC[al:D] = [ab] * (D - al)
    for b, r in list(k.items()):
        aD = [(a, y) for a, y in r
                 if aC[a] == aC[b]]
        if aD:
            k[b] = aD
        else:
            del k[b]

'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
bG = '''
def bO(d, v, G, ai, l, aj):
    ak = M if l is None else 0
    if l is None and (aj != 1 or len(ai) > 8):
        exec(aQ, globals())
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
            j = cm(d, k, l)
        elif aj == 1:
            j = aU(d, k)
            ak = 0
        else:
            exec(bz, globals())
            j = bU(d, k, aj == 2)
        if len(j) == 1:
            c = next(iter(j.values()))
            return [-1 if (F := c[a]) == x else F >> ak
                    for a in G]
        return [-1 if (F := j[b][a]) == x else F >> ak
                for b, a in zip(v, G)]

    exec(bF, globals())
    return bN(d, v, G, l, ak)


def ci(d, q, v, G, l, aj):
    ai = set(v)
    if l is None and q >= 1024 and len(ai) * 4 >= len(d):
        exec(bx, globals())
        T = aR(d)
        if T is not None:
            return bM(T, v, G)
    return bO(d, v, G, ai, l, aj)
'''


def bv(W, av):
    with open(W, "wb") as U:
        U.write(av)


bI = '''
def bQ(d, v, G):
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
            f = o & w
            if o != c[f]:
                continue
            C = d[f]
            ah -= len(C) + 1
            if ah < 0:
                return None
            p = o - f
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
        bi, aW = sys.argv[1:]
    else:
        aV, = posix.listdir("/input")
        bi = "/input/" + aV
        aW = "/output/" + aV[:-3] + ".out"

    with open(bi, "rb") as bh:
        n, m, q = map(int, bh.readline().split())
        ad = bh.read()
    if not m:
        am = iter(ad.split())
        av = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(am, am)])
        bv(aW, av)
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
        bt = dict.fromkeys(ae)

    ao = 3 * m
    if ae is None:
        J = ad.split(None, ao)
        aA = J.pop().split()
    else:
        J = ad.split()
        aA = b" ".join(bt).split()
    del ad

    v = None
    if ae is None and q >= 8192:
        b = aA[0]
        if b == aA[-2] and aA[::2].count(b) == q:
            v = [int(b)] * q
            G = list(map(int, aA[1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    aL = J[2]
    l = None
    if aL == J[3 * (m // 2) + 2] == J[ao - 1]:
        aB = J[2:ao:3]
        if aB.count(aL) == m:
            l = int(aL)
        del aB
    # This sample selects a strategy. The heap also handles every larger weight.
    aP = l is None and n <= 128 and m <= 256 and q <= 128
    if l is not None:
        exec(bK, globals())
    elif not aP:
        from _heapq import heapify, heappop, heappush
    ax = (l is None and m >= 1024 and
             sum(E not in (b"0", b"1", b"2")
                 for E in J[2:ao:3 * (m // 16)]) <= 1)
    aj = int(ax)
    if (l is None and not ax and 3 * n <= m <= 5 * n
            and all(len(E) <= 5
                    for E in J[2:ao:3 * max(1, m // 24)])):
        aj = 2
    aS = len(aL) <= 9 and len(J[ao - 1]) <= 9
    if l is not None:
        del J[2:ao:3]
    d = bS(n, map(int, J), l is not None, aS)
    if v is None:
        az = list(map(int, aA))
        v = az[::2]
        G = az[1::2]
    K = None
    if aP:
        exec(bI, globals())
        K = bQ(d, v, G)
        if K is None:
            from _heapq import heapify, heappop, heappush
    if K is None:
        exec(bG, globals())
        K = ci(d, q, v, G, l, aj)
    if ae is None and len(K) >= 8192:
        av = (b"%d" + b"\n%d" * (len(K) - 1)) % tuple(K)
    else:
        U = map(str, K)
        if ae is not None:
            ce = dict(zip(bt, U))
            U = map(ce.__getitem__, ae)
        av = "\n".join(U).encode()
    bv(aW, av)
    posix._exit(0)


if __name__ == "__main__":
    I()

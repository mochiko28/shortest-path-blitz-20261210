import posix
import sys

def cm(n, ai, aH, bm):
    d = [[] for _ in range(n)]
    if aH:
        for b, a in zip(ai, ai):
            d[b].append(a)
    elif bm:
        cy = 1 << O
        for b, a, p in zip(ai, ai, ai):
            d[b].append(p * cy + a)
    else:
        for b, a, p in zip(ai, ai, ai):
            d[b].append((p << O) | a)
    return d


bO = '''
def bl(d):
    Y = [y] * len(d)
    for b, C in enumerate(d):
        ak = -1
        V = y
        for e in C:
            a = e & z
            if a == b:
                continue
            if ak != -1 and ak != a:
                return None
            ak = a
            if e < V:
                V = e
        Y[b] = V

    # Each exit must end at a sink or lead straight back to the source.
    for b, e in enumerate(Y):
        if e != y:
            aN = Y[e & z]
            if aN != y and (aN & z) != b:
                return None
    return Y


def cg(Y, x, I):
    M = []
    for b, a in zip(x, I):
        e = Y[b]
        if b == a:
            M.append(0)
        elif e != y and (e & z) == a:
            M.append(e >> O)
        else:
            M.append(-1)
    return M
'''


ce = '''
def bH(d, b, B, c, J, p):
    c[b] = J
    if not B or not d[b]:
        return

    aW = J + y
    if p == 0:
        bt = [b]
        while bt:
            f = bt.pop()
            B.discard(f)
            if not B:
                break
            for a in d[f]:
                if c[a] >= aW:
                    c[a] = J
                    bt.append(a)
    else:
        if not J and p >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            ba = [b]
            bw = 0
            bv = 127
            for aj, f in enumerate(ba):
                bg = c[f] + p
                for a in d[f]:
                    if c[a] >= aW:
                        c[a] = bg
                        ba.append(a)
                if aj == bv:
                    B.difference_update(ba[bw:])
                    if not B:
                        return
                    bw = len(ba)
                    bv += 128
            return
        aC = [b]
        bg = J + p
        while aC and B:
            bB = []
            for f in aC:
                B.discard(f)
                if not B:
                    break
                for a in d[f]:
                    if c[a] >= aW:
                        c[a] = bg
                        bB.append(a)
            aC = bB
            bg += p


def cK(d, j, p):
    h = {}
    for b, v in j.items():
        c = h[b] = [y] * len(d)
        bH(d, b, v, c, 0, p)
    return h
'''


az = '''
def bI(C, b):
    V = {}
    for e in C:
        a = e & z
        if a != b and e < V.get(a, y):
            V[a] = e
    return V.values()


def aP(d, b, B, c, J, N, cD=True):
    w = z
    E = J + b
    c[b] = E
    if not B or not d[b]:
        return

    bu = b + 1
    K = len(B)
    for a in B:
        N[a] = bu

    C = d[b]
    if not J and len(C) >= max(64, len(d) // 4):
        # A fresh distance array can record the best seed for each target.
        ae = y
        bJ = []
        for l in C:
            a = l & w
            bE = c[a]
            if l < bE:
                if bE is ae:
                    bJ.append(a)
                c[a] = l
        g = [c[a] for a in bJ]
        heapify(g)
    elif len(C) >= 64:
        g = [J + e for e in bI(C, b)]
        for l in g:
            c[l & w] = l
        heapify(g)
    else:
        g = [E]

    while g:
        l = heappop(g)
        f = l & w
        if l != c[f]:
            continue
        if N[f] == bu:
            K -= 1
            if not K:
                break
        o = l - f
        for e in d[f]:
            a = e & w
            r = o + e
            if r < c[a]:
                c[a] = r
                if cD:
                    aN = d[a]
                    if len(aN) <= 1 and N[a] != bu:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not aN:
                            continue
                        aU, = aN
                        r += aU - a
                        a = aU & w
                        if r >= c[a]:
                            continue
                        c[a] = r
                heappush(g, r)
'''


bU = '''
def cB(d, b, B, c):
    bf = {a for a in B if not d[a]}
    B.difference_update(bf)
    c[b] = b
    g = []
    w = z
    C = d[b]
    if len(C) >= len(d) // 2:
        ae = y
        for l in C:
            a = l & w
            if l < c[a]:
                c[a] = l
        for a, R in enumerate(d):
            if not R or a == b or c[a] == ae:
                continue
            # A return to the source cannot improve any label.
            for e in R:
                if (e & w) != b:
                    g.append(c[a])
                    break
    else:
        for l in bI(C, b):
            a = l & w
            c[a] = l
            if d[a]:
                g.append(l)
    heapify(g)

    be = None
    while g:
        if not B and be is None:
            be = max((c[a] >> O for a in bf), default=0)
        l = heappop(g)
        if be is not None and l >> O >= be:
            break
        f = l & z
        if l != c[f]:
            continue
        B.discard(f)
        if not B and not bf:
            break
        o = l ^ f
        for e in d[f]:
            a = e & z
            r = o + e
            if r < c[a]:
                c[a] = r
                if d[a]:
                    heappush(g, r)
'''




bX = '''
def bk(d):
    # A nondecreasing prefix is a shortest-path potential if every arc
    # respects it and every consecutive step has a tight edge.
    c = [y] * len(d)
    at = c.copy()
    w = z
    o = 0
    for f, C in enumerate(d):
        l = o + f
        if l > at[f]:
            return None
        c[f] = l
        an = y
        ad = f + 1
        for e in C:
            a = e & w
            if a == ad:
                if e < an:
                    an = e
            elif a > ad:
                r = o + e
                if r < at[a]:
                    at[a] = r
        if an == y and ad < len(d):
            return None
        o += an - ad
    return c


'''


cb = '''
def cC(d, u, cF):
    c = [y] * len(d)
    aI = [0] * len(d)
    c[u] = u
    g = [u]
    while g:
        l = heappop(g)
        f = l & z
        if l != c[f]:
            continue
        o = l ^ f
        w = aI[f] | cF.get(f, 0)
        aI[f] = w
        for e in d[f]:
            a = e & z
            r = o + e
            if r < c[a]:
                c[a] = r
                aI[a] = w
                heappush(g, r)
    return c, aI


def cj(d, j, u, h, N):
    X = {b: 1 << i for i, b in enumerate(j) if b != u}
    au = None
    if u == 0 and len(d[0]) < 16 and any(e & z == 1 for e in d[0]):
        exec(bX, globals())
        au = bk(d)
    if au is None:
        ao, aI = cC(d, u, X)
    else:
        ao = au
    h[u] = ao
    del j[u]
    for b, v in j.items():
        c = [y] * len(d)
        P = X[b]
        if au is None:
            aZ = {a for a in v if aI[a] & P}
        else:
            aZ = {a for a in v if a >= b}
        aP(d, b, v - aZ, c, 0, N)
        # A suffix of a shortest path is itself shortest.
        J = ao[b] & ~z
        for a in aZ:
            c[a] = ao[a] - J
        h[b] = c
    return h
'''


bT = '''
def cs(d, j):
    w = z
    ae = y
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & w) <= b:
                return None

    h = {}
    for b, v in j.items():
        c = h[b] = [ae] * len(d)
        c[b] = b
        G = max(v, default=b)
        if G <= b or not d[b]:
            continue
        E = G
        for e in d[b]:
            a = e & w
            if e < c[a]:
                c[a] = e
                if a < E:
                    E = a
        for f in range(E, G):
            l = c[f]
            if l != ae:
                o = l - f
                for e in d[f]:
                    a = e & w
                    r = o + e
                    if r < c[a]:
                        c[a] = r
    return h
'''


bS = '''
def ct(d, j):
    w = z
    ae = y
    G = 1 + max(max(v, default=b) for b, v in j.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for f in range(G, len(d)):
        for e in d[f]:
            if e & w < G:
                return None
    h = {}
    for b, v in j.items():
        c = h[b] = [ae] * len(d)
        c[b] = b
        if b >= G or not v:
            continue
        E = G
        for e in d[b]:
            a = e & w
            if a <= b:
                return None
            if e < c[a]:
                c[a] = e
                if a < E:
                    E = a
        for f in range(E, G):
            l = c[f]
            if l != ae:
                o = l - f
                for e in d[f]:
                    a = e & w
                    if a <= f:
                        return None
                    r = o + e
                    if r < c[a]:
                        c[a] = r
    return h

'''


bV = '''
def cf(d, j):
    h = {}
    X = O
    w = z
    u = ag = None
    for b in j:
        if len(d[b]) > 32:
            continue
        for e in d[b]:
            a = e & w
            if (a != b and e >> X <= 1 and a in j
                    and len(d[a]) <= 32 and b in d[a]):
                u, ag = b, a
                break
        if ag is not None:
            break
    if ag is not None:
        j = {u: j[u], **j}
    for b, v in j.items():
        if b in h:
            continue
        c = h[b] = [y] * len(d)
        c[b] = 0
        K = len(v)
        if not K:
            continue
        N = [False] * len(d)
        for a in v:
            N[a] = True
        aJ = ([b], [], [])
        aL = []
        o = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while K:
            aA, br, bd = aJ
            cq = (aA.append, br.append, bd.append)
            while aL and aL[0] >> X <= o:
                aA.append(heappop(aL) & w)
            for f in aA:
                if c[f] != o:
                    continue
                if N[f]:
                    K -= 1
                    if not K:
                        break
                for e in d[f]:
                    a = e & w
                    p = e >> X
                    r = o + p
                    if r < c[a]:
                        c[a] = r
                        try:
                            cq[p](a)
                        except IndexError:
                            heappush(aL, (r << X) | a)
            aA.clear()
            if br or bd:
                aJ = (br, bd, aA)
                o += 1
            elif aL:
                o = aL[0] >> X
            else:
                break
        # Reuse only after the ordinary root search has exhausted its frontier.
        if b == u and K:
            ao = h[u]
            if not ao[ag]:
                h[ag] = ao
            else:
                # The direct arcs give d(root, partner) = 1 and d(partner, root) = 0.
                # A partner path improves on the root label iff every edge is tight.
                c = h[ag] = ao.copy()
                c[ag] = 0
                bF = [ag]
                for f in bF:
                    o = ao[f]
                    for e in d[f]:
                        a = e & w
                        r = o + (e >> X)
                        # A root relaxation cannot beat the certified root
                        # label, so it cannot revisit an already lowered one.
                        if r == c[a]:
                            c[a] = r - 1
                            bF.append(a)
    return h
'''


def bn(d, j):
    exec(bV, globals())
    return cf(d, j)


cd = '''
def cl(d, aF, b, a):
    cu = (d, aF)
    bb = ([y] * len(d), [y] * len(d))
    bb[0][b] = b
    bb[1][a] = a
    aE = ([b], [a])
    V = y
    am = 1024
    while aE[0] and aE[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((aE[0][0] >> O) + (aE[1][0] >> O)
                >= V >> O):
            return V
        aX = len(aE[0]) > len(aE[1])
        g = aE[aX]
        c = bb[aX]
        cx = bb[not aX]
        l = heappop(g)
        f = l & z
        if l != c[f]:
            continue
        am -= 1
        if not am:
            return None
        o = l - f
        for e in cu[aX][f]:
            ak = e & z
            r = o + e
            if r < c[ak]:
                c[ak] = r
                heappush(g, r)
                bD = cx[ak]
                if bD != y:
                    bA = r + bD - 2 * ak
                    if bA < V:
                        V = bA
    return V


def cI(d, j):
    # Nearby targets often settle before building a reverse graph would pay off.
    bC = 0
    for b, v in j.items():
        cv = {e & z for e in d[b]}
        bC += len(v - cv)
    if bC < 8:
        return None

    aF = [[] for _ in d]
    for b, R in enumerate(d):
        for e in R:
            a = e & z
            aF[a].append(e - a + b)

    h = {}
    N = [0] * len(d)
    aw = False
    for b, v in j.items():
        c = h[b] = [y] * len(d)
        c[b] = b
        for a in v:
            H = cl(d, aF, b, a)
            if H is None:
                if not aw:
                    exec(az, globals())
                    aw = True
                c = h[b] = [y] * len(d)
                aP(d, b, v, c, 0, N)
                break
            if H != y:
                c[a] = H + a
    return h
'''


bR = '''
def cp(d, j):
    h = {}
    # Drain every improvement in a 128-distance block before advancing.
    ay = O + 7
    w = z
    cn = 1 << (O + 17)
    aw = False
    for b, v in j.items():
        c = h[b] = [cn] * len(d)
        c[b] = b
        if not v:
            continue
        B = bytearray(len(d))
        for a in v:
            B[a] = 1
        K = len(v)
        aJ = [[] for _ in range(1024)]
        aJ[0].append(b)
        for R in aJ:
            for l in R:
                f = l & w
                if l != c[f]:
                    continue
                if B[f]:
                    B[f] = 0
                    K -= 1
                o = l - f
                for e in d[f]:
                    a = e & w
                    r = o + e
                    if r < c[a]:
                        c[a] = r
                        aJ[r >> ay].append(r)
            if not K:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if K:
            if not aw:
                exec(az, globals())
                aw = True
            c = h[b] = [y] * len(d)
            aP(d, b, v, c, 0, [0] * len(d))
    return h
'''


bN = '''
def bG(d, b, c):
    w = z
    T = heappop
    al = heappush
    c[b] = b
    g = [b]
    # Bound speculative forwarding across the whole search. Once the budget
    # is spent, later improvements go through the heap in distance order.
    K = len(d)
    while g:
        l = T(g)
        f = l & w
        if l is not c[f]:
            continue
        C = d[f]
        o = l - f
        for e in C:
            a = e & w
            r = o + e
            while r < c[a]:
                c[a] = r
                R = d[a]
                if len(R) != 1 or not K:
                    if R:
                        al(g, r)
                    break
                K -= 1
                aU, = R
                r += aU - a
                a = aU & w
'''


bY = '''
def cw(d, j, u, aT):
    n = len(d)
    ab = u if aT == 1 else n - 1 - u
    af = list(range(n))
    if aT == -1:
        af.reverse()
    af = af[ab:] + af[:ab]
    bh = list(range(n - ab, n)) + list(range(n - ab))
    if aT == -1:
        bh.reverse()
    c = [y] * n
    at = c.copy()
    w = z
    o = 0
    for Q, f in enumerate(af):
        l = o + f
        if l > at[f]:
            return None
        c[f] = l
        bj = Q + 1
        if bj == n:
            break
        an = y
        for e in d[f]:
            a = e & w
            bK = bh[a]
            if bK == bj:
                if e < an:
                    an = e
            elif bK > bj:
                r = o + e
                if r < at[a]:
                    at[a] = r
        if an == y:
            return None
        o += an - af[bj]

    h = {u: c}
    aw = False
    for b, v in j.items():
        if b == u:
            continue
        cG = bh[b]
        aD = {a for a in v if bh[a] < cG}
        bs = h[b] = [y] * n
        if aD:
            if not aw:
                exec(az, globals())
                N = [0] * n
                aw = True
            aP(d, b, aD, bs, 0, N)
        bs[b] = b
        J = c[b] - b
        for a in v - aD:
            bs[a] = c[a] - J
    return h
'''


bQ = '''
def cH(d, j, u):
    K = set(j)
    K.remove(u)
    U = {u}
    aa = [u]
    am = 32
    for f in aa:
        for e in d[f]:
            if not am:
                return False
            am -= 1
            a = e & z
            if a not in U:
                U.add(a)
                K.discard(a)
                if not K:
                    return True
                aa.append(a)
    return False


def co(d, j, bx):
    bL = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(j) <= 8
            and 8 <= sum(map(len, j.values())) <= 64):
        exec(cd, globals())
        h = cI(d, j)
        if h is not None:
            return h
    if bx and min(map(len, j.values()), default=128) >= 128:
        exec(bR, globals())
        return cp(d, j)
    if len(d) >= 4096 and 2 <= len(j) <= 8 and min(map(len, j.values()), default=128) >= 128:
        n = len(d)
        for u in j:
            ad = (u - 1) % n
            if (ad in j and len(d[u]) <= 32
                    and max([(u - b) % n for b in j]) < len(j)
                    and ad in [e & z for e in d[u]]):
                exec(bY, globals())
                h = cw(d, j, u, -1)
                if h is not None:
                    return h
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for f in j:
            if min([e & z for e in d[f][:8]], default=f + 1) <= f:
                break
        else:
            if (len(j) > 1
                    and max(map(len, map(d.__getitem__, j))) >= bL
                    and min(map(len, j.values()), default=128) >= 128):
                exec(bS, globals())
                h = ct(d, j)
            else:
                exec(bT, globals())
                h = cs(d, j)
            if h is not None:
                return h
    exec(az, globals())
    h = {}
    N = [0] * len(d)
    if 2 <= len(j) <= 8 and min(map(len, j.values()), default=128) >= 128:
        u = min(j)
        if cH(d, j, u):
            exec(cb, globals())
            return cj(d, j, u, h, N)

    aY = len(d) >= 4096 and len(j) >= 3 and max(map(len, map(d.__getitem__, j))) < 64
    for b, v in j.items():
        c = h[b] = [y] * len(d)
        C = d[b]
        if (v and len(j) == 1 and len(C) >= bL
                and [not d[e & z] for e in C].count(True) * 2 >= len(C)):
            exec(bU, globals())
            cB(d, b, v, c)
        elif (len(d) >= 4096 and len(C) < 64
              and (3 * len(v) >= len(d)
                   or aY and 5 * len(v) >= len(d))):
            if "bG" not in globals():
                exec(bN, globals())
            bG(d, b, c)
        else:
            aP(d, b, v, c, 0, N, not bx)
    return h
'''

bW = '''
def ch(d, x, I, p, ay):
    M = [-1] * len(x)
    j = {}
    for aj, (b, a) in enumerate(zip(x, I)):
        if b == a:
            M[aj] = 0
        else:
            j.setdefault(b, []).append((a, aj))

    if p is None and len(d) >= 8192 and len(j) >= 64 and len(x) <= 4096:
        bq = range(0, len(x), max(1, len(x) // 16))
        if sum(abs(x[i] - I[i]) > 256 for i in bq) * 2 >= len(bq):
            exec(bP, globals())
            cr(d, j)

    c = [y] * len(d)
    N = [0] * len(d) if p is None else None
    J = 0
    for b, v in j.items():
        B = {a for a, _ in v}
        # Labels from earlier searches lie above the current distance window.
        J -= y
        if p is None:
            aP(d, b, B, c, J, N)
        else:
            bH(d, b, B, c, J, p)
        aW = J + y
        for a, aj in v:
            H = c[a]
            if H < aW:
                M[aj] = (H - J) >> ay
    return M
'''


bP = '''
def cr(d, j):
    w = z
    for f in range(0, len(d), max(1, len(d) // 32)):
        if any(abs((e & w) - f) > 256 for e in d[f]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    ap = []
    ab = k = 0
    for f, R in enumerate(d):
        for e in R:
            a = e & w
            if a > k:
                k = a
            elif a < ab:
                while ap and ap[-1] > a:
                    ap.pop()
                ab = ap[-1] if ap else 0
        if f == k:
            ab = k = f + 1
            ap.append(ab)
    if len(ap) == 1:
        return
    aS = [0] * len(d)
    for aj, G in enumerate(ap):
        ab = ap[aj - 1] if aj else 0
        aS[ab:G] = [aj] * (G - ab)
    for b, v in list(j.items()):
        aV = [(a, A) for a, A in v
                 if aS[a] == aS[b]]
        if aV:
            j[b] = aV
        else:
            del j[b]

'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
ca = '''
def ci(d, x, I, av, p, aG):
    ay = O if p is None else 0
    if p is None and len(av) > 8:
        exec(az, globals())
    if len(av) <= 8:
        if len(av) == 1:
            b = next(iter(av))
            v = set(I)
            v.discard(b)
            j = {b: v}
        else:
            j = {b: set() for b in av}
            for b, a in zip(x, I):
                if b != a:
                    j[b].add(a)

        if p is not None:
            h = cK(d, j, p)
        elif aG == 1:
            h = bn(d, j)
            ay = 0
        else:
            exec(bQ, globals())
            h = co(d, j, aG == 2)
        if len(h) == 1:
            c = next(iter(h.values()))
            return [-1 if (H := c[a]) == y else H >> ay
                    for a in I]
        return [-1 if (H := h[b][a]) == y else H >> ay
                for b, a in zip(x, I)]

    exec(bW, globals())
    return ch(d, x, I, p, ay)


def cE(d, q, x, I, p, aG):
    av = set(x)
    if p is None and q >= 1024 and len(av) * 4 >= len(d):
        exec(bO, globals())
        Y = bl(d)
        if Y is not None:
            return cg(Y, x, I)
    return ci(d, x, I, av, p, aG)
'''


def bM(W, aK):
    with open(W, "wb") as S:
        S.write(aK)


cc = '''
def ck(d, x, I):
    h = {}
    w = z
    X = O
    ae = y
    am = 4096
    for b in set(x):
        c = h[b] = [ae] * len(d)
        c[b] = b
        ar = [b]
        for l in ar:
            f = l & w
            if l != c[f]:
                continue
            C = d[f]
            am -= len(C) + 1
            if am < 0:
                return None
            o = l - f
            for e in C:
                a = e & w
                r = o + e
                if r < c[a]:
                    c[a] = r
                    ar.append(r)
    return [-1 if (H := h[b][a]) == ae else H >> X
            for b, a in zip(x, I)]
'''


bZ = '''
def cJ(ac, q):
    Z = ac.rsplit(bytes((10,)), q + 1)
    ac = Z.pop(0)
    Z.pop()
    aQ = dict.fromkeys(Z)
    return Z, aQ, ac.split(), b" ".join(aQ).split()


def cA(S, Z, aQ):
    cz = dict(zip(aQ, S))
    return map(cz.__getitem__, Z)
'''


def F():
    global O, z, y, heapify, heappop, heappush
    if len(sys.argv) > 1:
        bz, bp = sys.argv[1:]
    else:
        bo, = posix.listdir("/input")
        bz = "/input/" + bo
        bp = "/output/" + bo[:-3] + ".out"

    with open(bz, "rb") as by:
        n, m, q = map(int, by.readline().split())
        ac = by.read()
    if not m:
        aq = iter(ac.split())
        aK = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(aq, aq)])
        bM(bp, aK)
        posix._exit(0)

    import gc

    gc.disable()
    O = (n - 1).bit_length()
    z = (1 << O) - 1
    y = 10**18 << O

    Z = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and ac.endswith(b"\n") and (
            (ah := len(set(ac[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(ac[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and ah <= 62
            and len(set(ac[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        exec(bZ, globals())
        Z, aQ, L, aO = cJ(ac, q)

    aB = 3 * m
    if Z is None:
        L = ac.split(None, aB)
        aO = L.pop().split()
    del ac

    x = None
    if Z is None and q >= 8192:
        b = aO[0]
        if b == aO[-2] and aO[::2].count(b) == q:
            x = [int(b)] * q
            I = list(map(int, aO[1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    bc = L[2]
    p = None
    if bc == L[3 * (m // 2) + 2] == L[aB - 1]:
        aR = L[2:aB:3]
        if aR.count(bc) == m:
            p = int(bc)
        del aR
    # This sample selects a strategy. The heap also handles every larger weight.
    bi = p is None and n <= 128 and m <= 256 and q <= 128
    if p is not None:
        exec(ce, globals())
    elif not bi:
        from _heapq import heapify, heappop, heappush
    aM = (p is None and m >= 1024 and
             sum(D not in (b"0", b"1", b"2")
                 for D in L[2:aB:3 * (m // 16)]) <= 1)
    aG = int(aM)
    if (p is None and not aM and 3 * n <= m <= 5 * n
            and all(len(D) <= 5
                    for D in L[2:aB:3 * max(1, m // 24)])):
        aG = 2
    bm = len(bc) <= 9 and len(L[aB - 1]) <= 9
    if p is not None:
        del L[2:aB:3]
    d = cm(n, map(int, L), p is not None, bm)
    if x is None:
        ax = list(map(int, aO))
        x = ax[::2]
        I = ax[1::2]
    M = None
    if bi:
        exec(cc, globals())
        M = ck(d, x, I)
        if M is None:
            from _heapq import heapify, heappop, heappush
    if M is None:
        exec(ca, globals())
        M = cE(d, q, x, I, p, aG)
    if Z is None and len(M) >= 8192:
        aK = (b"%d" + b"\n%d" * (len(M) - 1)) % tuple(M)
    else:
        S = map(str, M)
        if Z is not None:
            S = cA(S, Z, aQ)
        aK = "\n".join(S).encode()
    bM(bp, aK)
    posix._exit(0)


if __name__ == "__main__":
    F()

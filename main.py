import posix
import sys

def cl(n, ag, aG, bl):
    d = [[] for _ in range(n)]
    if aG:
        for b, a in zip(ag, ag):
            d[b].append(a)
    elif bl:
        cx = 1 << O
        for b, a, p in zip(ag, ag, ag):
            d[b].append(p * cx + a)
    else:
        for b, a, p in zip(ag, ag, ag):
            d[b].append((p << O) | a)
    return d


bO = '''
def bk(d):
    X = [y] * len(d)
    for b, C in enumerate(d):
        ai = -1
        U = y
        for e in C:
            a = e & z
            if a == b:
                continue
            if ai != -1 and ai != a:
                return None
            ai = a
            if e < U:
                U = e
        X[b] = U

    # Each exit must end at a sink or lead straight back to the source.
    for b, e in enumerate(X):
        if e != y:
            aM = X[e & z]
            if aM != y and (aM & z) != b:
                return None
    return X


def cf(X, x, I):
    M = []
    for b, a in zip(x, I):
        e = X[b]
        if b == a:
            M.append(0)
        elif e != y and (e & z) == a:
            M.append(e >> O)
        else:
            M.append(-1)
    return M
'''


cd = '''
def bG(d, b, B, c, J, p):
    c[b] = J
    if not B or not d[b]:
        return

    aV = J + y
    if p == 0:
        bs = [b]
        while bs:
            f = bs.pop()
            B.discard(f)
            if not B:
                break
            for a in d[f]:
                if c[a] >= aV:
                    c[a] = J
                    bs.append(a)
    else:
        if not J and p >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            aZ = [b]
            bv = 0
            bu = 127
            for ah, f in enumerate(aZ):
                bf = c[f] + p
                for a in d[f]:
                    if c[a] >= aV:
                        c[a] = bf
                        aZ.append(a)
                if ah == bu:
                    B.difference_update(aZ[bv:])
                    if not B:
                        return
                    bv = len(aZ)
                    bu += 128
            return
        aB = [b]
        bf = J + p
        while aB and B:
            bA = []
            for f in aB:
                B.discard(f)
                if not B:
                    break
                for a in d[f]:
                    if c[a] >= aV:
                        c[a] = bf
                        bA.append(a)
            aB = bA
            bf += p


def cH(d, j, p):
    h = {}
    for b, u in j.items():
        c = h[b] = [y] * len(d)
        bG(d, b, u, c, 0, p)
    return h
'''


ay = '''
def bH(C, b):
    U = {}
    for e in C:
        a = e & z
        if a != b and e < U.get(a, y):
            U[a] = e
    return U.values()


def aP(d, b, B, c, J, N, cB=True):
    w = z
    D = J + b
    c[b] = D
    if not B or not d[b]:
        return

    bt = b + 1
    K = len(B)
    for a in B:
        N[a] = bt

    C = d[b]
    if not J and len(C) >= max(64, len(d) // 4):
        # A fresh distance array can record the best seed for each target.
        ac = y
        bI = []
        for l in C:
            a = l & w
            bD = c[a]
            if l < bD:
                if bD is ac:
                    bI.append(a)
                c[a] = l
        g = [c[a] for a in bI]
        heapify(g)
    elif len(C) >= 64:
        g = [J + e for e in bH(C, b)]
        for l in g:
            c[l & w] = l
        heapify(g)
    else:
        g = [D]

    while g:
        l = heappop(g)
        f = l & w
        if l != c[f]:
            continue
        if N[f] == bt:
            K -= 1
            if not K:
                break
        o = l - f
        for e in d[f]:
            a = e & w
            r = o + e
            if r < c[a]:
                c[a] = r
                if cB:
                    aM = d[a]
                    if len(aM) <= 1 and N[a] != bt:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not aM:
                            continue
                        aT, = aM
                        r += aT - a
                        a = aT & w
                        if r >= c[a]:
                            continue
                        c[a] = r
                heappush(g, r)
'''


bU = '''
def cz(d, b, B, c):
    be = {a for a in B if not d[a]}
    B.difference_update(be)
    c[b] = b
    g = []
    w = z
    C = d[b]
    if len(C) >= len(d) // 2:
        ac = y
        for l in C:
            a = l & w
            if l < c[a]:
                c[a] = l
        for a, R in enumerate(d):
            if not R or a == b or c[a] == ac:
                continue
            # A return to the source cannot improve any label.
            for e in R:
                if (e & w) != b:
                    g.append(c[a])
                    break
    else:
        for l in bH(C, b):
            a = l & w
            c[a] = l
            if d[a]:
                g.append(l)
    heapify(g)

    bd = None
    while g:
        if not B and bd is None:
            bd = max((c[a] >> O for a in be), default=0)
        l = heappop(g)
        if bd is not None and l >> O >= bd:
            break
        f = l & z
        if l != c[f]:
            continue
        B.discard(f)
        if not B and not be:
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
def bj(d):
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
        ab = f + 1
        for e in C:
            a = e & w
            if a == ab:
                if e < an:
                    an = e
            elif a > ab:
                r = o + e
                if r < at[a]:
                    at[a] = r
        if an == y and ab < len(d):
            return None
        o += an - ab
    return c


'''


ca = '''
def cA(d, v, cD):
    c = [y] * len(d)
    aH = [0] * len(d)
    c[v] = v
    g = [v]
    while g:
        l = heappop(g)
        f = l & z
        if l != c[f]:
            continue
        o = l ^ f
        w = aH[f] | cD.get(f, 0)
        aH[f] = w
        for e in d[f]:
            a = e & z
            r = o + e
            if r < c[a]:
                c[a] = r
                aH[a] = w
                heappush(g, r)
    return c, aH


def ci(d, j, v, h, N):
    W = {b: 1 << i for i, b in enumerate(j) if b != v}
    au = None
    if v == 0 and len(d[0]) < 16 and any(e & z == 1 for e in d[0]):
        exec(bX, globals())
        au = bj(d)
    if au is None:
        ao, aH = cA(d, v, W)
    else:
        ao = au
    h[v] = ao
    del j[v]
    for b, u in j.items():
        c = [y] * len(d)
        P = W[b]
        if au is None:
            aY = {a for a in u if aH[a] & P}
        else:
            aY = {a for a in u if a >= b}
        aP(d, b, u - aY, c, 0, N)
        # A suffix of a shortest path is itself shortest.
        J = ao[b] & ~z
        for a in aY:
            c[a] = ao[a] - J
        h[b] = c
    return h
'''


bT = '''
def cr(d, j):
    w = z
    ac = y
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & w) <= b:
                return None

    h = {}
    for b, u in j.items():
        c = h[b] = [ac] * len(d)
        c[b] = b
        F = max(u, default=b)
        if F <= b or not d[b]:
            continue
        D = F
        for e in d[b]:
            a = e & w
            if e < c[a]:
                c[a] = e
                if a < D:
                    D = a
        for f in range(D, F):
            l = c[f]
            if l != ac:
                o = l - f
                for e in d[f]:
                    a = e & w
                    r = o + e
                    if r < c[a]:
                        c[a] = r
    return h
'''


bS = '''
def cs(d, j):
    w = z
    ac = y
    F = 1 + max(max(u, default=b) for b, u in j.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for f in range(F, len(d)):
        for e in d[f]:
            if e & w < F:
                return None
    h = {}
    for b, u in j.items():
        c = h[b] = [ac] * len(d)
        c[b] = b
        if b >= F or not u:
            continue
        D = F
        for e in d[b]:
            a = e & w
            if a <= b:
                return None
            if e < c[a]:
                c[a] = e
                if a < D:
                    D = a
        for f in range(D, F):
            l = c[f]
            if l != ac:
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
def ce(d, j):
    h = {}
    W = O
    w = z
    v = ae = None
    for b in j:
        if len(d[b]) > 32:
            continue
        for e in d[b]:
            a = e & w
            if (a != b and e >> W <= 1 and a in j
                    and len(d[a]) <= 32 and b in d[a]):
                v, ae = b, a
                break
        if ae is not None:
            break
    if ae is not None:
        j = {v: j[v], **j}
    for b, u in j.items():
        if b in h:
            continue
        c = h[b] = [y] * len(d)
        c[b] = 0
        K = len(u)
        if not K:
            continue
        N = [False] * len(d)
        for a in u:
            N[a] = True
        aI = ([b], [], [])
        aK = []
        o = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while K:
            az, bq, bc = aI
            cp = (az.append, bq.append, bc.append)
            while aK and aK[0] >> W <= o:
                az.append(heappop(aK) & w)
            for f in az:
                if c[f] != o:
                    continue
                if N[f]:
                    K -= 1
                    if not K:
                        break
                for e in d[f]:
                    a = e & w
                    p = e >> W
                    r = o + p
                    if r < c[a]:
                        c[a] = r
                        try:
                            cp[p](a)
                        except IndexError:
                            heappush(aK, (r << W) | a)
            az.clear()
            if bq or bc:
                aI = (bq, bc, az)
                o += 1
            elif aK:
                o = aK[0] >> W
            else:
                break
        # Reuse only after the ordinary root search has exhausted its frontier.
        if b == v and K:
            ao = h[v]
            if not ao[ae]:
                h[ae] = ao
            else:
                # The direct arcs give d(root, partner) = 1 and d(partner, root) = 0.
                # A partner path improves on the root label iff every edge is tight.
                c = h[ae] = ao.copy()
                c[ae] = 0
                bE = [ae]
                for f in bE:
                    o = ao[f]
                    for e in d[f]:
                        a = e & w
                        r = o + (e >> W)
                        # A root relaxation cannot beat the certified root
                        # label, so it cannot revisit an already lowered one.
                        if r == c[a]:
                            c[a] = r - 1
                            bE.append(a)
    return h
'''


def bm(d, j):
    exec(bV, globals())
    return ce(d, j)


cc = '''
def ck(d, aE, b, a):
    ct = (d, aE)
    ba = ([y] * len(d), [y] * len(d))
    ba[0][b] = b
    ba[1][a] = a
    aD = ([b], [a])
    U = y
    al = 1024
    while aD[0] and aD[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((aD[0][0] >> O) + (aD[1][0] >> O)
                >= U >> O):
            return U
        aW = len(aD[0]) > len(aD[1])
        g = aD[aW]
        c = ba[aW]
        cw = ba[not aW]
        l = heappop(g)
        f = l & z
        if l != c[f]:
            continue
        al -= 1
        if not al:
            return None
        o = l - f
        for e in ct[aW][f]:
            ai = e & z
            r = o + e
            if r < c[ai]:
                c[ai] = r
                heappush(g, r)
                bC = cw[ai]
                if bC != y:
                    bz = r + bC - 2 * ai
                    if bz < U:
                        U = bz
    return U


def cG(d, j):
    # Nearby targets often settle before building a reverse graph would pay off.
    bB = 0
    for b, u in j.items():
        cu = {e & z for e in d[b]}
        bB += len(u - cu)
    if bB < 8:
        return None

    aE = [[] for _ in d]
    for b, R in enumerate(d):
        for e in R:
            a = e & z
            aE[a].append(e - a + b)

    h = {}
    N = [0] * len(d)
    aw = False
    for b, u in j.items():
        c = h[b] = [y] * len(d)
        c[b] = b
        for a in u:
            H = ck(d, aE, b, a)
            if H is None:
                if not aw:
                    exec(ay, globals())
                    aw = True
                c = h[b] = [y] * len(d)
                aP(d, b, u, c, 0, N)
                break
            if H != y:
                c[a] = H + a
    return h
'''


bR = '''
def co(d, j):
    h = {}
    # Drain every improvement in a 128-distance block before advancing.
    ax = O + 7
    w = z
    cm = 1 << (O + 17)
    aw = False
    for b, u in j.items():
        c = h[b] = [cm] * len(d)
        c[b] = b
        if not u:
            continue
        B = bytearray(len(d))
        for a in u:
            B[a] = 1
        K = len(u)
        aI = [[] for _ in range(1024)]
        aI[0].append(b)
        for R in aI:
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
                        aI[r >> ax].append(r)
            if not K:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if K:
            if not aw:
                exec(ay, globals())
                aw = True
            c = h[b] = [y] * len(d)
            aP(d, b, u, c, 0, [0] * len(d))
    return h
'''


bN = '''
def bF(d, b, c):
    w = z
    S = heappop
    aj = heappush
    c[b] = b
    g = [b]
    # Bound speculative forwarding across the whole search. Once the budget
    # is spent, later improvements go through the heap in distance order.
    K = len(d)
    while g:
        l = S(g)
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
                        aj(g, r)
                    break
                K -= 1
                aT, = R
                r += aT - a
                a = aT & w
'''


bY = '''
def cv(d, j, v, aS):
    n = len(d)
    aa = v if aS == 1 else n - 1 - v
    ad = list(range(n))
    if aS == -1:
        ad.reverse()
    ad = ad[aa:] + ad[:aa]
    bg = list(range(n - aa, n)) + list(range(n - aa))
    if aS == -1:
        bg.reverse()
    c = [y] * n
    at = c.copy()
    w = z
    o = 0
    for Q, f in enumerate(ad):
        l = o + f
        if l > at[f]:
            return None
        c[f] = l
        bi = Q + 1
        if bi == n:
            break
        an = y
        for e in d[f]:
            a = e & w
            bJ = bg[a]
            if bJ == bi:
                if e < an:
                    an = e
            elif bJ > bi:
                r = o + e
                if r < at[a]:
                    at[a] = r
        if an == y:
            return None
        o += an - ad[bi]

    h = {v: c}
    aw = False
    for b, u in j.items():
        if b == v:
            continue
        cE = bg[b]
        aC = {a for a in u if bg[a] < cE}
        br = h[b] = [y] * n
        if aC:
            if not aw:
                exec(ay, globals())
                N = [0] * n
                aw = True
            aP(d, b, aC, br, 0, N)
        br[b] = b
        J = c[b] - b
        for a in u - aC:
            br[a] = c[a] - J
    return h
'''


bQ = '''
def cF(d, j, v):
    K = set(j)
    K.remove(v)
    T = {v}
    Z = [v]
    al = 32
    for f in Z:
        for e in d[f]:
            if not al:
                return False
            al -= 1
            a = e & z
            if a not in T:
                T.add(a)
                K.discard(a)
                if not K:
                    return True
                Z.append(a)
    return False


def cn(d, j, bw):
    bL = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(j) <= 8
            and 8 <= sum(map(len, j.values())) <= 64):
        exec(cc, globals())
        h = cG(d, j)
        if h is not None:
            return h
    if bw and all(len(u) >= 128 for u in j.values()):
        exec(bR, globals())
        return co(d, j)
    if len(d) >= 4096 and 2 <= len(j) <= 8 and all(len(u) >= 128 for u in j.values()):
        n = len(d)
        for v in j:
            ab = (v - 1) % n
            if (ab in j and len(d[v]) <= 32
                    and all((v - b) % n < len(j) for b in j)
                    and any(e & z == ab for e in d[v])):
                exec(bY, globals())
                h = cv(d, j, v, -1)
                if h is not None:
                    return h
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for f in j:
            if any(e & z <= f for e in d[f][:8]):
                break
        else:
            if (len(j) > 1
                    and any(len(d[b]) >= bL for b in j)
                    and all(len(u) >= 128 for u in j.values())):
                exec(bS, globals())
                h = cs(d, j)
            else:
                exec(bT, globals())
                h = cr(d, j)
            if h is not None:
                return h
    exec(ay, globals())
    h = {}
    N = [0] * len(d)
    if 2 <= len(j) <= 8 and all(len(u) >= 128 for u in j.values()):
        v = min(j)
        if cF(d, j, v):
            exec(ca, globals())
            return ci(d, j, v, h, N)

    aX = len(d) >= 4096 and len(j) >= 3 and all(len(d[b]) < 64 for b in j)
    for b, u in j.items():
        c = h[b] = [y] * len(d)
        C = d[b]
        if (u and len(j) == 1 and len(C) >= bL
                and sum(not d[e & z] for e in C) * 2 >= len(C)):
            exec(bU, globals())
            cz(d, b, u, c)
        elif (len(d) >= 4096 and len(C) < 64
              and (3 * len(u) >= len(d)
                   or aX and 5 * len(u) >= len(d))):
            if "bF" not in globals():
                exec(bN, globals())
            bF(d, b, c)
        else:
            aP(d, b, u, c, 0, N, not bw)
    return h
'''

bW = '''
def cg(d, x, I, p, ax):
    M = [-1] * len(x)
    j = {}
    for ah, (b, a) in enumerate(zip(x, I)):
        if b == a:
            M[ah] = 0
        else:
            j.setdefault(b, []).append((a, ah))

    if p is None and len(d) >= 8192 and len(j) >= 64 and len(x) <= 4096:
        bp = range(0, len(x), max(1, len(x) // 16))
        if sum(abs(x[i] - I[i]) > 256 for i in bp) * 2 >= len(bp):
            exec(bP, globals())
            cq(d, j)

    c = [y] * len(d)
    N = [0] * len(d) if p is None else None
    J = 0
    for b, u in j.items():
        B = {a for a, _ in u}
        # Labels from earlier searches lie above the current distance window.
        J -= y
        if p is None:
            aP(d, b, B, c, J, N)
        else:
            bG(d, b, B, c, J, p)
        aV = J + y
        for a, ah in u:
            H = c[a]
            if H < aV:
                M[ah] = (H - J) >> ax
    return M
'''


bP = '''
def cq(d, j):
    w = z
    for f in range(0, len(d), max(1, len(d) // 32)):
        if any(abs((e & w) - f) > 256 for e in d[f]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    ap = []
    aa = k = 0
    for f, R in enumerate(d):
        for e in R:
            a = e & w
            if a > k:
                k = a
            elif a < aa:
                while ap and ap[-1] > a:
                    ap.pop()
                aa = ap[-1] if ap else 0
        if f == k:
            aa = k = f + 1
            ap.append(aa)
    if len(ap) == 1:
        return
    aR = [0] * len(d)
    for ah, F in enumerate(ap):
        aa = ap[ah - 1] if ah else 0
        aR[aa:F] = [ah] * (F - aa)
    for b, u in list(j.items()):
        aU = [(a, A) for a, A in u
                 if aR[a] == aR[b]]
        if aU:
            j[b] = aU
        else:
            del j[b]

'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
bZ = '''
def ch(d, x, I, av, p, aF):
    ax = O if p is None else 0
    if p is None and len(av) > 8:
        exec(ay, globals())
    if len(av) <= 8:
        if len(av) == 1:
            b = next(iter(av))
            u = set(I)
            u.discard(b)
            j = {b: u}
        else:
            j = {b: set() for b in av}
            for b, a in zip(x, I):
                if b != a:
                    j[b].add(a)

        if p is not None:
            h = cH(d, j, p)
        elif aF == 1:
            h = bm(d, j)
            ax = 0
        else:
            exec(bQ, globals())
            h = cn(d, j, aF == 2)
        if len(h) == 1:
            c = next(iter(h.values()))
            return [-1 if (H := c[a]) == y else H >> ax
                    for a in I]
        return [-1 if (H := h[b][a]) == y else H >> ax
                for b, a in zip(x, I)]

    exec(bW, globals())
    return cg(d, x, I, p, ax)


def cC(d, q, x, I, p, aF):
    av = set(x)
    if p is None and q >= 1024 and len(av) * 4 >= len(d):
        exec(bO, globals())
        X = bk(d)
        if X is not None:
            return cf(X, x, I)
    return ch(d, x, I, av, p, aF)
'''


def bM(V, aJ):
    with open(V, "wb") as Y:
        Y.write(aJ)


cb = '''
def cj(d, x, I):
    h = {}
    w = z
    W = O
    ac = y
    al = 4096
    for b in set(x):
        c = h[b] = [ac] * len(d)
        c[b] = b
        ar = [b]
        for l in ar:
            f = l & w
            if l != c[f]:
                continue
            C = d[f]
            al -= len(C) + 1
            if al < 0:
                return None
            o = l - f
            for e in C:
                a = e & w
                r = o + e
                if r < c[a]:
                    c[a] = r
                    ar.append(r)
    return [-1 if (H := h[b][a]) == ac else H >> W
            for b, a in zip(x, I)]
'''


def E():
    global O, z, y, heapify, heappop, heappush
    if len(sys.argv) > 1:
        by, bo = sys.argv[1:]
    else:
        bn, = posix.listdir("/input")
        by = "/input/" + bn
        bo = "/output/" + bn[:-3] + ".out"

    with open(by, "rb") as bx:
        n, m, q = map(int, bx.readline().split())
        ak = bx.read()
    if not m:
        aq = iter(ak.split())
        aJ = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(aq, aq)])
        bM(bo, aJ)
        posix._exit(0)

    import gc

    gc.disable()
    O = (n - 1).bit_length()
    z = (1 << O) - 1
    y = 10**18 << O

    am = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and ak.endswith(b"\n") and (
            (af := len(set(ak[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(ak[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and af <= 62
            and len(set(ak[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        am = ak.rsplit(b"\n", q + 1)
        ak = am.pop(0)
        am.pop()
        bK = dict.fromkeys(am)

    aA = 3 * m
    if am is None:
        L = ak.split(None, aA)
        aO = L.pop().split()
    else:
        L = ak.split()
        aO = b" ".join(bK).split()
    del ak

    x = None
    if am is None and q >= 8192:
        b = aO[0]
        if b == aO[-2] and aO[::2].count(b) == q:
            x = [int(b)] * q
            I = list(map(int, aO[1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    bb = L[2]
    p = None
    if bb == L[3 * (m // 2) + 2] == L[aA - 1]:
        aQ = L[2:aA:3]
        if aQ.count(bb) == m:
            p = int(bb)
        del aQ
    # This sample selects a strategy. The heap also handles every larger weight.
    bh = p is None and n <= 128 and m <= 256 and q <= 128
    if p is not None:
        exec(cd, globals())
    elif not bh:
        from _heapq import heapify, heappop, heappush
    aL = (p is None and m >= 1024 and
             sum(G not in (b"0", b"1", b"2")
                 for G in L[2:aA:3 * (m // 16)]) <= 1)
    aF = int(aL)
    if (p is None and not aL and 3 * n <= m <= 5 * n
            and all(len(G) <= 5
                    for G in L[2:aA:3 * max(1, m // 24)])):
        aF = 2
    bl = len(bb) <= 9 and len(L[aA - 1]) <= 9
    if p is not None:
        del L[2:aA:3]
    d = cl(n, map(int, L), p is not None, bl)
    if x is None:
        aN = list(map(int, aO))
        x = aN[::2]
        I = aN[1::2]
    M = None
    if bh:
        exec(cb, globals())
        M = cj(d, x, I)
        if M is None:
            from _heapq import heapify, heappop, heappush
    if M is None:
        exec(bZ, globals())
        M = cC(d, q, x, I, p, aF)
    if am is None and len(M) >= 8192:
        aJ = (b"%d" + b"\n%d" * (len(M) - 1)) % tuple(M)
    else:
        Y = map(str, M)
        if am is not None:
            cy = dict(zip(bK, Y))
            Y = map(cy.__getitem__, am)
        aJ = "\n".join(Y).encode()
    bM(bo, aJ)
    posix._exit(0)


if __name__ == "__main__":
    E()

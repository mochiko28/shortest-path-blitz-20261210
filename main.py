import posix
import sys

def ck(n, ae, aE, bk):
    d = [[] for _ in range(n)]
    if aE:
        for b, a in zip(ae, ae):
            d[b].append(a)
    elif bk:
        cw = 1 << P
        for b, a, p in zip(ae, ae, ae):
            d[b].append(p * cw + a)
    else:
        for b, a, p in zip(ae, ae, ae):
            d[b].append((p << P) | a)
    return d


bN = '''
def bj(d):
    X = [x] * len(d)
    for b, D in enumerate(d):
        ag = -1
        T = x
        for e in D:
            a = e & z
            if a == b:
                continue
            if ag != -1 and ag != a:
                return None
            ag = a
            if e < T:
                T = e
        X[b] = T

    # Each exit must end at a sink or lead straight back to the source.
    for b, e in enumerate(X):
        if e != x:
            aK = X[e & z]
            if aK != x and (aK & z) != b:
                return None
    return X


def ce(X, y, I):
    M = []
    for b, a in zip(y, I):
        e = X[b]
        if b == a:
            M.append(0)
        elif e != x and (e & z) == a:
            M.append(e >> P)
        else:
            M.append(-1)
    return M
'''


cc = '''
def bF(d, b, B, c, J, p):
    c[b] = J
    if not B or not d[b]:
        return

    aT = J + x
    if p == 0:
        br = [b]
        while br:
            f = br.pop()
            B.discard(f)
            if not B:
                break
            for a in d[f]:
                if c[a] >= aT:
                    c[a] = J
                    br.append(a)
    else:
        if not J and p >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            aW = [b]
            bu = 0
            bt = 127
            for af, f in enumerate(aW):
                bc = c[f] + p
                for a in d[f]:
                    if c[a] >= aT:
                        c[a] = bc
                        aW.append(a)
                if af == bt:
                    B.difference_update(aW[bu:])
                    if not B:
                        return
                    bu = len(aW)
                    bt += 128
            return
        az = [b]
        bc = J + p
        while az and B:
            bA = []
            for f in az:
                B.discard(f)
                if not B:
                    break
                for a in d[f]:
                    if c[a] >= aT:
                        c[a] = bc
                        bA.append(a)
            az = bA
            bc += p


def cG(d, j, p):
    h = {}
    for b, u in j.items():
        c = h[b] = [x] * len(d)
        bF(d, b, u, c, 0, p)
    return h
'''


aw = '''
def bG(D, b):
    T = {}
    for e in D:
        a = e & z
        if a != b and e < T.get(a, x):
            T[a] = e
    return T.values()


def aN(d, b, B, c, J, O, cA=True):
    w = z
    C = J + b
    c[b] = C
    if not B or not d[b]:
        return

    bs = b + 1
    K = len(B)
    for a in B:
        O[a] = bs

    D = d[b]
    if not J and len(D) >= max(64, len(d) // 4):
        # A fresh distance array can record the best seed for each target.
        V = x
        bH = []
        for l in D:
            a = l & w
            bd = c[a]
            if l < bd:
                if bd is V:
                    bH.append(a)
                c[a] = l
        g = [c[a] for a in bH]
        heapify(g)
    elif len(D) >= 64:
        g = [J + e for e in bG(D, b)]
        for l in g:
            c[l & w] = l
        heapify(g)
    else:
        g = [C]

    while g:
        l = heappop(g)
        f = l & w
        if l != c[f]:
            continue
        if O[f] == bs:
            K -= 1
            if not K:
                break
        o = l - f
        for e in d[f]:
            a = e & w
            r = o + e
            if r < c[a]:
                c[a] = r
                if cA:
                    aK = d[a]
                    if len(aK) <= 1 and O[a] != bs:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not aK:
                            continue
                        aR, = aK
                        r += aR - a
                        a = aR & w
                        if r >= c[a]:
                            continue
                        c[a] = r
                heappush(g, r)
'''


bT = '''
def cy(d, b, B, c):
    bb = {a for a in B if not d[a]}
    B.difference_update(bb)
    c[b] = b
    g = []
    w = z
    D = d[b]
    if len(D) >= len(d) // 2:
        V = x
        for l in D:
            a = l & w
            if l < c[a]:
                c[a] = l
        for a, S in enumerate(d):
            if not S or a == b or c[a] == V:
                continue
            # A return to the source cannot improve any label.
            for e in S:
                if (e & w) != b:
                    g.append(c[a])
                    break
    else:
        for l in bG(D, b):
            a = l & w
            c[a] = l
            if d[a]:
                g.append(l)
    heapify(g)

    ba = None
    while g:
        if not B and ba is None:
            ba = max((c[a] >> P for a in bb), default=0)
        l = heappop(g)
        if ba is not None and l >> P >= ba:
            break
        f = l & z
        if l != c[f]:
            continue
        B.discard(f)
        if not B and not bb:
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




bW = '''
def bi(d):
    # A nondecreasing prefix is a shortest-path potential if every arc
    # respects it and every consecutive step has a tight edge.
    c = [x] * len(d)
    ap = c.copy()
    w = z
    o = 0
    for f, D in enumerate(d):
        l = o + f
        if l > ap[f]:
            return None
        c[f] = l
        al = x
        ab = f + 1
        for e in D:
            a = e & w
            if a == ab:
                if e < al:
                    al = e
            elif a > ab:
                r = o + e
                if r < ap[a]:
                    ap[a] = r
        if al == x and ab < len(d):
            return None
        o += al - ab
    return c


'''


bZ = '''
def cz(d, v, cC):
    c = [x] * len(d)
    aF = [0] * len(d)
    c[v] = v
    g = [v]
    while g:
        l = heappop(g)
        f = l & z
        if l != c[f]:
            continue
        o = l ^ f
        w = aF[f] | cC.get(f, 0)
        aF[f] = w
        for e in d[f]:
            a = e & z
            r = o + e
            if r < c[a]:
                c[a] = r
                aF[a] = w
                heappush(g, r)
    return c, aF


def ch(d, j, v, h, O):
    W = {b: 1 << i for i, b in enumerate(j) if b != v}
    ar = None
    if v == 0 and len(d[0]) < 16 and any(e & z == 1 for e in d[0]):
        exec(bW, globals())
        ar = bi(d)
    if ar is None:
        aj, aF = cz(d, v, W)
    else:
        aj = ar
    h[v] = aj
    del j[v]
    for b, u in j.items():
        c = [x] * len(d)
        Q = W[b]
        if ar is None:
            bh = {a for a in u if aF[a] & Q}
        else:
            bh = {a for a in u if a >= b}
        aN(d, b, u - bh, c, 0, O)
        # A suffix of a shortest path is itself shortest.
        J = aj[b] & ~z
        for a in bh:
            c[a] = aj[a] - J
        h[b] = c
    return h
'''


bS = '''
def cq(d, j):
    w = z
    V = x
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & w) <= b:
                return None

    h = {}
    for b, u in j.items():
        c = h[b] = [V] * len(d)
        c[b] = b
        F = max(u, default=b)
        if F <= b or not d[b]:
            continue
        C = F
        for e in d[b]:
            a = e & w
            if e < c[a]:
                c[a] = e
                if a < C:
                    C = a
        for f in range(C, F):
            l = c[f]
            if l != V:
                o = l - f
                for e in d[f]:
                    a = e & w
                    r = o + e
                    if r < c[a]:
                        c[a] = r
    return h
'''


bR = '''
def cr(d, j):
    w = z
    V = x
    F = 1 + max(max(u, default=b) for b, u in j.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for f in range(F, len(d)):
        for e in d[f]:
            if e & w < F:
                return None
    h = {}
    for b, u in j.items():
        c = h[b] = [V] * len(d)
        c[b] = b
        if b >= F or not u:
            continue
        C = F
        for e in d[b]:
            a = e & w
            if a <= b:
                return None
            if e < c[a]:
                c[a] = e
                if a < C:
                    C = a
        for f in range(C, F):
            l = c[f]
            if l != V:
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


bU = '''
def cd(d, j):
    h = {}
    W = P
    w = z
    v = ac = None
    for b in j:
        if len(d[b]) > 32:
            continue
        for e in d[b]:
            a = e & w
            if (a != b and e >> W <= 1 and a in j
                    and len(d[a]) <= 32 and b in d[a]):
                v, ac = b, a
                break
        if ac is not None:
            break
    if ac is not None:
        j = {v: j[v], **j}
    for b, u in j.items():
        if b in h:
            continue
        c = h[b] = [x] * len(d)
        c[b] = 0
        K = len(u)
        if not K:
            continue
        O = bytearray(len(d))
        for a in u:
            O[a] = 1
        aG = ([b], [], [])
        aI = []
        o = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while K:
            ax, bp, aZ = aG
            co = (ax.append, bp.append, aZ.append)
            while aI and aI[0] >> W <= o:
                ax.append(heappop(aI) & w)
            for f in ax:
                if c[f] != o:
                    continue
                if O[f]:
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
                            co[p](a)
                        except IndexError:
                            heappush(aI, (r << W) | a)
            ax.clear()
            if bp or aZ:
                aG = (bp, aZ, ax)
                o += 1
            elif aI:
                o = aI[0] >> W
            else:
                break
        # Reuse only after the ordinary root search has exhausted its frontier.
        if b == v and K:
            aj = h[v]
            if not aj[ac]:
                h[ac] = aj
            else:
                # The direct arcs give d(root, partner) = 1 and d(partner, root) = 0.
                # A partner path improves on the root label iff every edge is tight.
                c = h[ac] = aj.copy()
                c[ac] = 0
                bD = [ac]
                for f in bD:
                    o = aj[f]
                    for e in d[f]:
                        a = e & w
                        r = o + (e >> W)
                        if r == aj[a] == c[a]:
                            c[a] = r - 1
                            bD.append(a)
    return h
'''


def bl(d, j):
    exec(bU, globals())
    return cd(d, j)


cb = '''
def cj(d, aC, b, a):
    cs = (d, aC)
    aX = ([x] * len(d), [x] * len(d))
    aX[0][b] = b
    aX[1][a] = a
    aB = ([b], [a])
    T = x
    aq = 1024
    while aB[0] and aB[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((aB[0][0] >> P) + (aB[1][0] >> P)
                >= T >> P):
            return T
        aU = len(aB[0]) > len(aB[1])
        g = aB[aU]
        c = aX[aU]
        cv = aX[not aU]
        l = heappop(g)
        f = l & z
        if l != c[f]:
            continue
        aq -= 1
        if not aq:
            return None
        o = l - f
        for e in cs[aU][f]:
            ag = e & z
            r = o + e
            if r < c[ag]:
                c[ag] = r
                heappush(g, r)
                bC = cv[ag]
                if bC != x:
                    bz = r + bC - 2 * ag
                    if bz < T:
                        T = bz
    return T


def cF(d, j):
    # Nearby targets often settle before building a reverse graph would pay off.
    bB = 0
    for b, u in j.items():
        ct = {e & z for e in d[b]}
        bB += len(u - ct)
    if bB < 8:
        return None

    aC = [[] for _ in d]
    for b, S in enumerate(d):
        for e in S:
            a = e & z
            aC[a].append(e - a + b)

    h = {}
    O = [0] * len(d)
    au = False
    for b, u in j.items():
        c = h[b] = [x] * len(d)
        c[b] = b
        for a in u:
            H = cj(d, aC, b, a)
            if H is None:
                if not au:
                    exec(aw, globals())
                    au = True
                c = h[b] = [x] * len(d)
                aN(d, b, u, c, 0, O)
                break
            if H != x:
                c[a] = H + a
    return h
'''


bQ = '''
def cn(d, j):
    h = {}
    # Drain every improvement in a 128-distance block before advancing.
    av = P + 7
    w = z
    cl = 1 << (P + 17)
    au = False
    for b, u in j.items():
        c = h[b] = [cl] * len(d)
        c[b] = b
        if not u:
            continue
        B = bytearray(len(d))
        for a in u:
            B[a] = 1
        K = len(u)
        aG = [[] for _ in range(1024)]
        aG[0].append(b)
        for S in aG:
            for l in S:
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
                        aG[r >> av].append(r)
            if not K:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if K:
            if not au:
                exec(aw, globals())
                au = True
            c = h[b] = [x] * len(d)
            aN(d, b, u, c, 0, [0] * len(d))
    return h
'''


bM = '''
def bE(d, b, c):
    V = x
    w = z
    c[b] = b
    g = [b]
    while g:
        l = heappop(g)
        f = l & w
        if l is not c[f]:
            continue
        D = d[f]
        o = l - f
        for e in D:
            a = e & w
            r = o + e
            # Forward first discoveries through a bounded singleton corridor.
            # Queue later improvements so they can become stale before forwarding.
            K = 32
            while r < (bd := c[a]):
                c[a] = r
                S = d[a]
                bv = len(S)
                if not bv:
                    break
                if bv != 1 or not K or bd is not V:
                    heappush(g, r)
                    break
                K -= 1
                aR, = S
                r += aR - a
                a = aR & w
'''


bX = '''
def cu(d, j, v, aQ):
    n = len(d)
    aa = v if aQ == 1 else n - 1 - v
    ah = list(range(n))
    if aQ == -1:
        ah.reverse()
    ah = ah[aa:] + ah[:aa]
    be = list(range(n - aa, n)) + list(range(n - aa))
    if aQ == -1:
        be.reverse()
    c = [x] * n
    ap = c.copy()
    w = z
    o = 0
    for R, f in enumerate(ah):
        l = o + f
        if l > ap[f]:
            return None
        c[f] = l
        bg = R + 1
        if bg == n:
            break
        al = x
        for e in d[f]:
            a = e & w
            bI = be[a]
            if bI == bg:
                if e < al:
                    al = e
            elif bI > bg:
                r = o + e
                if r < ap[a]:
                    ap[a] = r
        if al == x:
            return None
        o += al - ah[bg]

    h = {v: c}
    au = False
    for b, u in j.items():
        if b == v:
            continue
        cD = be[b]
        aA = {a for a in u if be[a] < cD}
        bq = h[b] = [x] * n
        if aA:
            if not au:
                exec(aw, globals())
                O = [0] * n
                au = True
            aN(d, b, aA, bq, 0, O)
        bq[b] = b
        J = c[b] - b
        for a in u - aA:
            bq[a] = c[a] - J
    return h
'''


bP = '''
def cE(d, j, v):
    K = set(j)
    K.remove(v)
    N = {v}
    Z = [v]
    aq = 32
    for f in Z:
        for e in d[f]:
            if not aq:
                return False
            aq -= 1
            a = e & z
            if a not in N:
                N.add(a)
                K.discard(a)
                if not K:
                    return True
                Z.append(a)
    return False


def cm(d, j, bw):
    bK = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(j) <= 8
            and 8 <= sum(map(len, j.values())) <= 64):
        exec(cb, globals())
        h = cF(d, j)
        if h is not None:
            return h
    if bw and all(len(u) >= 128 for u in j.values()):
        exec(bQ, globals())
        return cn(d, j)
    if len(d) >= 4096 and 2 <= len(j) <= 8 and all(len(u) >= 128 for u in j.values()):
        n = len(d)
        for v in j:
            ab = (v - 1) % n
            if (ab in j and len(d[v]) <= 32
                    and all((v - b) % n < len(j) for b in j)
                    and any(e & z == ab for e in d[v])):
                exec(bX, globals())
                h = cu(d, j, v, -1)
                if h is not None:
                    return h
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for f in j:
            if any(e & z <= f for e in d[f][:8]):
                break
        else:
            if (len(j) > 1
                    and any(len(d[b]) >= bK for b in j)
                    and all(len(u) >= 128 for u in j.values())):
                exec(bR, globals())
                h = cr(d, j)
            else:
                exec(bS, globals())
                h = cq(d, j)
            if h is not None:
                return h
    exec(aw, globals())
    h = {}
    O = [0] * len(d)
    if 2 <= len(j) <= 8 and all(len(u) >= 128 for u in j.values()):
        v = min(j)
        if cE(d, j, v):
            exec(bZ, globals())
            return ch(d, j, v, h, O)

    aV = len(d) >= 4096 and len(j) >= 3 and all(len(d[b]) < 64 for b in j)
    for b, u in j.items():
        c = h[b] = [x] * len(d)
        D = d[b]
        if (u and len(j) == 1 and len(D) >= bK
                and sum(not d[e & z] for e in D) * 2 >= len(D)):
            exec(bT, globals())
            cy(d, b, u, c)
        elif (len(d) >= 4096 and len(D) < 64
              and (3 * len(u) >= len(d)
                   or aV and 5 * len(u) >= len(d))):
            if "bE" not in globals():
                exec(bM, globals())
            bE(d, b, c)
        else:
            aN(d, b, u, c, 0, O, not bw)
    return h
'''

bV = '''
def cf(d, y, I, p, av):
    M = [-1] * len(y)
    j = {}
    for af, (b, a) in enumerate(zip(y, I)):
        if b == a:
            M[af] = 0
        else:
            j.setdefault(b, []).append((a, af))

    if p is None and len(d) >= 8192 and len(j) >= 64 and len(y) <= 4096:
        bo = range(0, len(y), max(1, len(y) // 16))
        if sum(abs(y[i] - I[i]) > 256 for i in bo) * 2 >= len(bo):
            exec(bO, globals())
            cp(d, j)

    c = [x] * len(d)
    O = [0] * len(d) if p is None else None
    J = 0
    for b, u in j.items():
        B = {a for a, _ in u}
        # Labels from earlier searches lie above the current distance window.
        J -= x
        if p is None:
            aN(d, b, B, c, J, O)
        else:
            bF(d, b, B, c, J, p)
        aT = J + x
        for a, af in u:
            H = c[a]
            if H < aT:
                M[af] = (H - J) >> av
    return M
'''


bO = '''
def cp(d, j):
    w = z
    for f in range(0, len(d), max(1, len(d) // 32)):
        if any(abs((e & w) - f) > 256 for e in d[f]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    am = []
    aa = k = 0
    for f, S in enumerate(d):
        for e in S:
            a = e & w
            if a > k:
                k = a
            elif a < aa:
                while am and am[-1] > a:
                    am.pop()
                aa = am[-1] if am else 0
        if f == k:
            aa = k = f + 1
            am.append(aa)
    if len(am) == 1:
        return
    aP = [0] * len(d)
    for af, F in enumerate(am):
        aa = am[af - 1] if af else 0
        aP[aa:F] = [af] * (F - aa)
    for b, u in list(j.items()):
        aS = [(a, A) for a, A in u
                 if aP[a] == aP[b]]
        if aS:
            j[b] = aS
        else:
            del j[b]

'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
bY = '''
def cg(d, y, I, at, p, aD):
    av = P if p is None else 0
    if p is None and len(at) > 8:
        exec(aw, globals())
    if len(at) <= 8:
        if len(at) == 1:
            b = next(iter(at))
            u = set(I)
            u.discard(b)
            j = {b: u}
        else:
            j = {b: set() for b in at}
            for b, a in zip(y, I):
                if b != a:
                    j[b].add(a)

        if p is not None:
            h = cG(d, j, p)
        elif aD == 1:
            h = bl(d, j)
            av = 0
        else:
            exec(bP, globals())
            h = cm(d, j, aD == 2)
        if len(h) == 1:
            c = next(iter(h.values()))
            return [-1 if (H := c[a]) == x else H >> av
                    for a in I]
        return [-1 if (H := h[b][a]) == x else H >> av
                for b, a in zip(y, I)]

    exec(bV, globals())
    return cf(d, y, I, p, av)


def cB(d, q, y, I, p, aD):
    at = set(y)
    if p is None and q >= 1024 and len(at) * 4 >= len(d):
        exec(bN, globals())
        X = bj(d)
        if X is not None:
            return ce(X, y, I)
    return cg(d, y, I, at, p, aD)
'''


def bL(U, aH):
    with open(U, "wb") as Y:
        Y.write(aH)


ca = '''
def ci(d, y, I):
    h = {}
    w = z
    W = P
    V = x
    aq = 4096
    for b in set(y):
        c = h[b] = [V] * len(d)
        c[b] = b
        ao = [b]
        for l in ao:
            f = l & w
            if l != c[f]:
                continue
            D = d[f]
            aq -= len(D) + 1
            if aq < 0:
                return None
            o = l - f
            for e in D:
                a = e & w
                r = o + e
                if r < c[a]:
                    c[a] = r
                    ao.append(r)
    return [-1 if (H := h[b][a]) == V else H >> W
            for b, a in zip(y, I)]
'''


def E():
    global P, z, x, heapify, heappop, heappush
    if len(sys.argv) > 1:
        by, bn = sys.argv[1:]
    else:
        bm, = posix.listdir("/input")
        by = "/input/" + bm
        bn = "/output/" + bm[:-3] + ".out"

    with open(by, "rb") as bx:
        n, m, q = map(int, bx.readline().split())
        ai = bx.read()
    if not m:
        an = iter(ai.split())
        aH = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(an, an)])
        bL(bn, aH)
        posix._exit(0)

    import gc

    gc.disable()
    P = (n - 1).bit_length()
    z = (1 << P) - 1
    x = 10**18 << P

    ak = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and ai.endswith(b"\n") and (
            (ad := len(set(ai[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(ai[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and ad <= 62
            and len(set(ai[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        ak = ai.rsplit(b"\n", q + 1)
        ai = ak.pop(0)
        ak.pop()
        bJ = dict.fromkeys(ak)

    ay = 3 * m
    if ak is None:
        L = ai.split(None, ay)
        aM = L.pop().split()
    else:
        L = ai.split()
        aM = b" ".join(bJ).split()
    del ai

    y = None
    if ak is None and q >= 8192:
        b = aM[0]
        if b == aM[-2] and aM[::2].count(b) == q:
            y = [int(b)] * q
            I = list(map(int, aM[1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    aY = L[2]
    p = None
    if aY == L[3 * (m // 2) + 2] == L[ay - 1]:
        aO = L[2:ay:3]
        if aO.count(aY) == m:
            p = int(aY)
        del aO
    # This sample selects a strategy. The heap also handles every larger weight.
    bf = p is None and n <= 128 and m <= 256 and q <= 128
    if p is not None:
        exec(cc, globals())
    elif not bf:
        from _heapq import heapify, heappop, heappush
    aJ = (p is None and m >= 1024 and
             sum(G not in (b"0", b"1", b"2")
                 for G in L[2:ay:3 * (m // 16)]) <= 1)
    aD = int(aJ)
    if (p is None and not aJ and 3 * n <= m <= 5 * n
            and all(len(G) <= 5
                    for G in L[2:ay:3 * max(1, m // 24)])):
        aD = 2
    bk = len(aY) <= 9 and len(L[ay - 1]) <= 9
    if p is not None:
        del L[2:ay:3]
    d = ck(n, map(int, L), p is not None, bk)
    if y is None:
        aL = list(map(int, aM))
        y = aL[::2]
        I = aL[1::2]
    M = None
    if bf:
        exec(ca, globals())
        M = ci(d, y, I)
        if M is None:
            from _heapq import heapify, heappop, heappush
    if M is None:
        exec(bY, globals())
        M = cB(d, q, y, I, p, aD)
    if ak is None and len(M) >= 8192:
        aH = (b"%d" + b"\n%d" * (len(M) - 1)) % tuple(M)
    else:
        Y = map(str, M)
        if ak is not None:
            cx = dict(zip(bJ, Y))
            Y = map(cx.__getitem__, ak)
        aH = "\n".join(Y).encode()
    bL(bn, aH)
    posix._exit(0)


if __name__ == "__main__":
    E()

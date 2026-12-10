import posix
import sys

def cF(n, aa, ak, bu):
    d = [[] for _ in range(n)]
    if ak:
        for b, a in zip(aa, aa):
            d[b].append(a)
    elif bu:
        bz = 1 << U
        for b, a, l in zip(aa, aa, aa):
            d[b].append(l * bz + a)
    else:
        for b, a, l in zip(aa, aa, aa):
            d[b].append((l << U) | a)
    return d


cg = '''
def bt(d):
    R = y
    x = A
    ag = [R] * len(d)
    for b, I in enumerate(d):
        av = -1
        af = R
        for e in I:
            a = e & x
            if a == b:
                continue
            if a != av:
                if av != -1:
                    return None
                av = a
            if e < af:
                af = e
        ag[b] = af

    # Each exit must end at a sink or lead straight back to the source.
    for b, e in enumerate(ag):
        if e != R:
            aU = ag[e & x]
            if aU != R and (aU & x) != b:
                return None
    return ag


def cz(ag, u, L):
    R = y
    x = A
    Z = U
    return [0 if b == a else
            e >> Z if (e := ag[b]) != R and e & x == a else -1
            for b, a in zip(u, L)]

'''


cx = '''
def bB(d, b, B, c, G, l):
    c[b] = G
    if not B or not d[b]:
        return

    bd = G + y
    if l == 0:
        bG = [b]
        while bG:
            g = bG.pop()
            B.discard(g)
            if not B:
                break
            for a in d[g]:
                if c[a] >= bd:
                    c[a] = G
                    bG.append(a)
    else:
        if not G and l >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            bh = [b]
            bJ = 0
            bI = 127
            for au, g in enumerate(bh):
                bn = c[g] + l
                for a in d[g]:
                    if c[a] >= bd:
                        c[a] = bn
                        bh.append(a)
                if au == bI:
                    B.difference_update(bh[bJ:])
                    if not B:
                        return
                    bJ = len(bh)
                    bI += 128
            return
        aL = [b]
        bn = G + l
        while aL and B:
            bR = []
            for g in aL:
                B.discard(g)
                if not B:
                    break
                for a in d[g]:
                    if c[a] >= bd:
                        c[a] = bn
                        bR.append(a)
            aL = bR
            bn += l


def df(d, k, l):
    j = {}
    n = len(d)
    if l >= 1 << 30 and n >= 4096 and len(k) > 1:
        for b, w in k.items():
            O = d[b]
            if w and len(O) == 1 and O[0] != b and O[0] in k:
                Q = O[0]
                # Every path from source to another vertex starts at successor.
                B = k[Q] | (w - {b})
                B.discard(Q)
                cc = j[Q] = [y] * n
                bB(d, Q, B, cc, 0, l)
                c = j[b] = [y] * n
                for a in w:
                    H = cc[a]
                    if H != y:
                        c[a] = l + H
                c[b] = 0
                break
    for b, w in k.items():
        if b not in j:
            c = j[b] = [y] * n
            bB(d, b, w, c, 0, l)
    return j
'''


aC = '''
def ca(I, b):
    af = {}
    for e in I:
        a = e & A
        if a != b and e < af.get(a, y):
            af[a] = e
    return af.values()


def aV(d, b, B, c, G, T, cY=True):
    x = A
    D = G + b
    c[b] = D
    if not B or not d[b]:
        return

    bH = b + 1
    K = len(B)
    for a in B:
        T[a] = bH

    I = d[b]
    if not G and len(I) >= max(64, len(d) // 4):
        # A fresh distance array can record the best seed for each target.
        R = y
        cb = []
        for o in I:
            a = o & x
            bV = c[a]
            if o < bV:
                if bV is R:
                    cb.append(a)
                c[a] = o
        f = [c[a] for a in cb]
        heapify(f)
    elif len(I) >= 64:
        f = [G + e for e in ca(I, b)]
        for o in f:
            c[o & x] = o
        heapify(f)
    else:
        f = [D]

    while f:
        o = heappop(f)
        g = o & x
        if o != c[g]:
            continue
        if T[g] == bH:
            K -= 1
            if not K:
                break
        p = o - g
        for e in d[g]:
            a = e & x
            r = p + e
            if r < c[a]:
                c[a] = r
                if cY:
                    aU = d[a]
                    if len(aU) <= 1 and T[a] != bH:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not aU:
                            continue
                        ba, = aU
                        r += ba - a
                        a = ba & x
                        if r >= c[a]:
                            continue
                        c[a] = r
                heappush(f, r)
'''


cm = '''
def cW(d, b, B, c):
    bm = {a for a in B if not d[a]}
    B.difference_update(bm)
    c[b] = b
    f = []
    x = A
    I = d[b]
    if len(I) >= len(d) // 2:
        R = y
        for o in I:
            a = o & x
            if o < c[a]:
                c[a] = o
        for a, O in enumerate(d):
            if not O or a == b or c[a] == R:
                continue
            # A return to the source cannot improve any label.
            for e in O:
                if (e & x) != b:
                    f.append(c[a])
                    break
    else:
        for o in ca(I, b):
            a = o & x
            c[a] = o
            if d[a]:
                f.append(o)
    heapify(f)

    bl = None
    while f:
        if not B and bl is None:
            bl = max((c[a] >> U for a in bm), default=0)
        o = heappop(f)
        if bl is not None and o >> U >= bl:
            break
        g = o & A
        if o != c[g]:
            continue
        B.discard(g)
        if not B and not bm:
            break
        p = o ^ g
        for e in d[g]:
            a = e & A
            r = p + e
            if r < c[a]:
                c[a] = r
                if d[a]:
                    heappush(f, r)
'''




cp = '''
def bs(d):
    # A nondecreasing prefix is a shortest-path potential if every arc
    # respects it and every consecutive step has a tight edge.
    c = [y] * len(d)
    aD = c.copy()
    x = A
    p = 0
    for g, I in enumerate(d):
        o = p + g
        if o > aD[g]:
            return None
        c[g] = o
        ay = y
        Q = g + 1
        for e in I:
            a = e & x
            if a == Q:
                if e < ay:
                    ay = e
            elif a > Q:
                r = p + e
                if r < aD[a]:
                    aD[a] = r
        if ay == y and Q < len(d):
            return None
        p += ay - Q
    return c


'''


ct = '''
def cX(d, v, da):
    c = [y] * len(d)
    aQ = [0] * len(d)
    c[v] = v
    f = [v]
    while f:
        o = heappop(f)
        g = o & A
        if o != c[g]:
            continue
        p = o ^ g
        x = aQ[g] | da.get(g, 0)
        aQ[g] = x
        for e in d[g]:
            a = e & A
            r = p + e
            if r < c[a]:
                c[a] = r
                aQ[a] = x
                heappush(f, r)
    return c, aQ


def cC(d, k, v, j, T):
    Z = {b: 1 << i for i, b in enumerate(k) if b != v}
    aE = None
    if v == 0 and len(d[0]) < 16 and any(e & A == 1 for e in d[0]):
        exec(cp, globals())
        aE = bs(d)
    if aE is None:
        az, aQ = cX(d, v, Z)
    else:
        az = aE
    j[v] = az
    del k[v]
    for b, w in k.items():
        c = [y] * len(d)
        S = Z[b]
        if aE is None:
            bg = {a for a in w if aQ[a] & S}
        else:
            bg = {a for a in w if a >= b}
        aV(d, b, w - bg, c, 0, T)
        # A suffix of a shortest path is itself shortest.
        G = az[b] & ~A
        for a in bg:
            c[a] = az[a] - G
        j[b] = c
    return j
'''


cl = '''
def cN(d, k):
    x = A
    R = y
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & x) <= b:
                return None

    j = {}
    for b, w in k.items():
        c = j[b] = [R] * len(d)
        c[b] = b
        N = max(w, default=b)
        if N <= b or not d[b]:
            continue
        D = N
        for e in d[b]:
            a = e & x
            if e < c[a]:
                c[a] = e
                if a < D:
                    D = a
        for g in range(D, N):
            o = c[g]
            if o != R:
                p = o - g
                for e in d[g]:
                    a = e & x
                    r = p + e
                    if r < c[a]:
                        c[a] = r
    return j
'''


ck = '''
def cO(d, k):
    x = A
    R = y
    N = 1 + max(max(w, default=b) for b, w in k.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for g in range(N, len(d)):
        for e in d[g]:
            if e & x < N:
                return None
    j = {}
    for b, w in k.items():
        c = j[b] = [R] * len(d)
        c[b] = b
        if b >= N or not w:
            continue
        D = N
        for e in d[b]:
            a = e & x
            if a <= b:
                return None
            if e < c[a]:
                c[a] = e
                if a < D:
                    D = a
        for g in range(D, N):
            o = c[g]
            if o != R:
                p = o - g
                for e in d[g]:
                    a = e & x
                    if a <= g:
                        return None
                    r = p + e
                    if r < c[a]:
                        c[a] = r
    return j

'''


cn = '''
def cy(d, k):
    j = {}
    Z = U
    x = A
    v = ao = None
    for b in k:
        if len(d[b]) > 32:
            continue
        for e in d[b]:
            a = e & x
            if (a != b and e >> Z <= 1 and a in k
                    and len(d[a]) <= 32 and b in d[a]):
                v, ao = b, a
                break
        if ao is not None:
            break
    if ao is not None:
        k = {v: k[v], **k}
    for b, w in k.items():
        if b in j:
            continue
        c = j[b] = [y] * len(d)
        c[b] = 0
        K = len(w)
        if not K:
            continue
        T = [False] * len(d)
        for a in w:
            T[a] = True
        aR = ([b], [], [])
        aT = []
        p = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while K:
            aI, bE, bb = aR
            cK = (aI.append, bE.append, bb.append)
            while aT and aT[0] >> Z <= p:
                aI.append(heappop(aT) & x)
            for g in aI:
                if c[g] != p:
                    continue
                if T[g]:
                    K -= 1
                    if not K:
                        break
                for e in d[g]:
                    a = e & x
                    l = e >> Z
                    r = p + l
                    if r < c[a]:
                        c[a] = r
                        try:
                            cK[l](a)
                        except IndexError:
                            heappush(aT, (r << Z) | a)
            aI.clear()
            if bE or bb:
                aR = (bE, bb, aI)
                p += 1
            elif aT:
                p = aT[0] >> Z
            else:
                break
        # Reuse only after the ordinary root search has exhausted its frontier.
        if b == v and K:
            az = j[v]
            if not az[ao]:
                j[ao] = az
            else:
                # The direct arcs give d(root, partner) = 1 and d(partner, root) = 0.
                # A partner path improves on the root label iff every edge is tight.
                c = j[ao] = az.copy()
                c[ao] = 0
                bW = [ao]
                for g in bW:
                    p = az[g]
                    for e in d[g]:
                        a = e & x
                        r = p + (e >> Z)
                        # A root relaxation cannot beat the certified root
                        # label, so it cannot revisit an already lowered one.
                        if r == c[a]:
                            c[a] = r - 1
                            bW.append(a)
    return j
'''


def bw(d, k):
    exec(cn, globals())
    return cy(d, k)


cv = '''
def cE(d, aO, b, a):
    cP = (d, aO)
    bi = ([y] * len(d), [y] * len(d))
    bi[0][b] = b
    bi[1][a] = a
    aN = ([b], [a])
    af = y
    ax = 1024
    while aN[0] and aN[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((aN[0][0] >> U) + (aN[1][0] >> U)
                >= af >> U):
            return af
        be = len(aN[0]) > len(aN[1])
        f = aN[be]
        c = bi[be]
        bU = bi[not be]
        o = heappop(f)
        g = o & A
        if o != c[g]:
            continue
        ax -= 1
        if not ax:
            return None
        p = o - g
        for e in cP[be][g]:
            av = e & A
            r = p + e
            if r < c[av]:
                c[av] = r
                heappush(f, r)
                bT = bU[av]
                if bT != y:
                    bN = r + bT - 2 * av
                    if bN < af:
                        af = bN
    return af


def dd(d, k):
    # Nearby targets often settle before building a reverse graph would pay off.
    bS = 0
    for b, w in k.items():
        cQ = {e & A for e in d[b]}
        bS += len(w - cQ)
    if bS < 8:
        return None

    aO = [[] for _ in d]
    for b, O in enumerate(d):
        for e in O:
            a = e & A
            aO[a].append(e - a + b)

    j = {}
    T = [0] * len(d)
    am = False
    for b, w in k.items():
        c = j[b] = [y] * len(d)
        c[b] = b
        for a in w:
            H = cE(d, aO, b, a)
            if H is None:
                if not am:
                    exec(aC, globals())
                    am = True
                c = j[b] = [y] * len(d)
                aV(d, b, w, c, 0, T)
                break
            if H != y:
                c[a] = H + a
    return j
'''


cj = '''
def cJ(d, k):
    j = {}
    # Drain every improvement in a 128-distance block before advancing.
    aG = U + 7
    x = A
    cH = 1 << (U + 17)
    am = False
    for b, w in k.items():
        c = j[b] = [cH] * len(d)
        c[b] = b
        if not w:
            continue
        B = bytearray(len(d))
        for a in w:
            B[a] = 1
        K = len(w)
        aR = [[] for _ in range(1024)]
        aR[0].append(b)
        for O in aR:
            for o in O:
                g = o & x
                if o != c[g]:
                    continue
                if B[g]:
                    B[g] = 0
                    K -= 1
                p = o - g
                for e in d[g]:
                    a = e & x
                    r = p + e
                    if r < c[a]:
                        c[a] = r
                        aR[r >> aG].append(r)
            if not K:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if K:
            if not am:
                exec(aC, globals())
                am = True
            c = j[b] = [y] * len(d)
            aV(d, b, w, c, 0, [0] * len(d))
    return j
'''


cf = '''
def bZ(d, b, c):
    x = A
    W = heappop
    ap = heappush
    c[b] = b
    f = [b]
    # Bound speculative forwarding across the whole search. Once the budget
    # is spent, later improvements go through the heap in distance order.
    K = len(d)
    while f:
        o = W(f)
        g = o & x
        if o is not c[g]:
            continue
        I = d[g]
        p = o - g
        for e in I:
            a = e & x
            r = p + e
            while r < c[a]:
                c[a] = r
                O = d[a]
                if len(O) != 1 or not K:
                    if O:
                        ap(f, r)
                    break
                K -= 1
                ba, = O
                r += ba - a
                a = ba & x
'''


cq = '''
def cS(d, k, v, aZ):
    n = len(d)
    P = v if aZ == 1 else n - 1 - v
    an = list(range(n))
    if aZ == -1:
        an.reverse()
    an = an[P:] + an[:P]
    bo = list(range(n - P, n)) + list(range(n - P))
    if aZ == -1:
        bo.reverse()
    c = [y] * n
    aD = c.copy()
    x = A
    p = 0
    for Y, g in enumerate(an):
        o = p + g
        if o > aD[g]:
            return None
        c[g] = o
        bp = Y + 1
        if bp == n:
            break
        ay = y
        for e in d[g]:
            a = e & x
            cd = bo[a]
            if cd == bp:
                if e < ay:
                    ay = e
            elif cd > bp:
                r = p + e
                if r < aD[a]:
                    aD[a] = r
        if ay == y:
            return None
        p += ay - an[bp]

    j = {v: c}
    am = False
    for b, w in k.items():
        if b == v:
            continue
        db = bo[b]
        aM = {a for a in w if bo[a] < db}
        bF = j[b] = [y] * n
        if aM:
            if not am:
                exec(aC, globals())
                T = [0] * n
                am = True
            aV(d, b, aM, bF, 0, T)
        bF[b] = b
        G = c[b] - b
        for a in w - aM:
            bF[a] = c[a] - G
    return j
'''


ci = '''
def dc(d, k, v):
    K = set(k)
    K.remove(v)
    M = {v}
    aj = [v]
    ax = 32
    for g in aj:
        for e in d[g]:
            if not ax:
                return False
            ax -= 1
            a = e & A
            if a not in M:
                M.add(a)
                K.discard(a)
                if not K:
                    return True
                aj.append(a)
    return False


def cI(d, k, bK):
    aH = max(64, len(d) // 4)
    if (len(d) >= 1024 and 2 <= len(k) <= 8
            and 8 <= sum(map(len, k.values())) <= 64):
        exec(cv, globals())
        j = dd(d, k)
        if j is not None:
            return j
    if bK and min(map(len, k.values()), default=128) >= 128:
        exec(cj, globals())
        return cJ(d, k)
    if len(d) >= 4096 and 2 <= len(k) <= 8 and min(map(len, k.values()), default=128) >= 128:
        n = len(d)
        for v in k:
            Q = (v - 1) % n
            if (Q in k and len(d[v]) <= 32
                    and max([(v - b) % n for b in k]) < len(k)
                    and Q in [e & A for e in d[v]]):
                exec(cq, globals())
                j = cS(d, k, v, -1)
                if j is not None:
                    return j
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for g in k:
            if min([e & A for e in d[g][:8]], default=g + 1) <= g:
                break
        else:
            if (len(k) > 1
                    and max(map(len, map(d.__getitem__, k))) >= aH
                    and min(map(len, k.values()), default=128) >= 128):
                exec(ck, globals())
                j = cO(d, k)
            else:
                exec(cl, globals())
                j = cN(d, k)
            if j is not None:
                return j
    am = False
    j = {}
    if 2 <= len(k) <= 8 and min(map(len, k.values()), default=128) >= 128:
        v = min(k)
        if dc(d, k, v):
            exec(ct, globals())
            exec(aC, globals())
            T = [0] * len(d)
            return cC(d, k, v, j, T)

    bf = len(d) >= 4096 and len(k) >= 3 and max(map(len, map(d.__getitem__, k))) < 64
    for b, w in k.items():
        c = j[b] = [y] * len(d)
        I = d[b]
        if (w and len(k) == 1 and len(I) >= aH
                and [not d[e & A] for e in I].count(True) * 2 >= len(I)):
            exec(cm, globals())
            cW(d, b, w, c)
        elif (len(d) >= 4096 and len(I) < 64
              and (3 * len(w) >= len(d)
                   or bf and 5 * len(w) >= len(d))):
            if "bZ" not in globals():
                exec(cf, globals())
            bZ(d, b, c)
        else:
            if not am:
                exec(aC, globals())
                am = True
                T = [0] * len(d)
            aV(d, b, w, c, 0, T, not bK)
    return j
'''

co = '''
def cA(d, u, L, l, aG):
    al = [-1] * len(u)
    k = {}
    for au, (b, a) in enumerate(zip(u, L)):
        if b == a:
            al[au] = 0
        else:
            k.setdefault(b, []).append((a, au))

    if l is None and len(d) >= 8192 and len(k) >= 64 and len(u) <= 4096:
        ad = range(0, len(u), max(1, len(u) // 16))
        if sum(abs(u[i] - L[i]) > 256 for i in ad) * 2 >= len(ad):
            exec(ch, globals())
            cM(d, k)

    c = [y] * len(d)
    T = [0] * len(d) if l is None else None
    G = 0
    for b, w in k.items():
        B = {a for a, _ in w}
        # Labels from earlier searches lie above the current distance window.
        G -= y
        if l is None:
            aV(d, b, B, c, G, T)
        else:
            bB(d, b, B, c, G, l)
        bd = G + y
        for a, au in w:
            H = c[a]
            if H < bd:
                al[au] = (H - G) >> aG
    return al
'''


ch = '''
def cM(d, k):
    x = A
    for g in range(0, len(d), max(1, len(d) // 32)):
        if any(abs((e & x) - g) > 256 for e in d[g]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    aA = []
    P = h = 0
    for g, O in enumerate(d):
        for e in O:
            a = e & x
            if a > h:
                h = a
            elif a < P:
                while aA and aA[-1] > a:
                    aA.pop()
                P = aA[-1] if aA else 0
        if g == h:
            P = h = g + 1
            aA.append(P)
    if len(aA) == 1:
        return
    aY = [0] * len(d)
    for au, N in enumerate(aA):
        P = aA[au - 1] if au else 0
        aY[P:N] = [au] * (N - P)
    for b, w in list(k.items()):
        bc = [(a, F) for a, F in w
                 if aY[a] == aY[b]]
        if bc:
            k[b] = bc
        else:
            del k[b]

'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
cs = '''
def cT(X, V, q, br):
    u = None
    if V is None and q >= 8192:
        ad = X[:64:2]
        D = ad[0]
        bA = len(set(ad))
        if bA <= 4 and (not br or bA == 1):
            bj = X[::2]
            if bA == 1 and D == bj[-1] and bj.count(D) == q:
                u = [int(D)] * q
            elif not br:
                cR = {aJ: int(aJ) for aJ in set(ad)}
                try:
                    u = list(map(cR.__getitem__, bj))
                except KeyError:
                    # A source absent from the sample can appear later.
                    pass
            if u is not None:
                L = list(map(int, X[1::2]))
            del bj
    if u is None:
        ai = list(map(int, X))
        u = ai[::2]
        L = ai[1::2]
    return u, L


def cB(d, u, L, aF, l, aw):
    aG = U if l is None else 0
    if l is None and len(aF) > 8:
        exec(aC, globals())
    if len(aF) <= 8:
        if len(aF) == 1:
            b = next(iter(aF))
            w = set(L)
            w.discard(b)
            k = {b: w}
        else:
            k = {b: set() for b in aF}
            for b, a in zip(u, L):
                k[b].add(a)
            for b, w in k.items():
                w.discard(b)

        if l is not None:
            j = df(d, k, l)
        elif aw == 1:
            j = bw(d, k)
            aG = 0
        else:
            exec(ci, globals())
            j = cI(d, k, aw == 2)
        if len(j) == 1:
            c = next(iter(j.values()))
            return [-1 if (H := c[a]) == y else H >> aG
                    for a in L]
        return [-1 if (H := j[b][a]) == y else H >> aG
                for b, a in zip(u, L)]

    exec(co, globals())
    return cA(d, u, L, l, aG)


def cZ(d, q, u, L, l, aw):
    aF = set(u)
    if l is None and q >= 1024 and len(aF) * 4 >= len(d):
        exec(cg, globals())
        ag = bt(d)
        if ag is not None:
            return cz(ag, u, L)
    return cB(d, u, L, aF, l, aw)
'''


def ce(ac, aS):
    with open(ac, "wb") as ab:
        ab.write(aS)


cu = '''
def cD(d, u, L):
    j = {}
    x = A
    Z = U
    R = y
    ax = 4096
    for b in set(u):
        c = j[b] = [R] * len(d)
        c[b] = b
        aq = [b]
        for o in aq:
            g = o & x
            if o != c[g]:
                continue
            I = d[g]
            ax -= len(I) + 1
            if ax < 0:
                return None
            p = o - g
            for e in I:
                a = e & x
                r = p + e
                if r < c[a]:
                    c[a] = r
                    aq.append(r)
    return [-1 if (H := j[b][a]) == R else H >> Z
            for b, a in zip(u, L)]
'''


cr = '''
def de(J, q):
    V = J.rsplit(bytes((10,)), q + 1)
    J = V.pop(0)
    V.pop()
    aX = dict.fromkeys(V)
    return V, aX, J, b" ".join(aX).split()


def cV(ab, V, aX):
    cU = dict(zip(aX, ab))
    return map(cU.__getitem__, V)
'''


cw = '''
def cG(n, m, J, X):
    d = [[] for _ in range(n)]
    bP = 3 * m
    bO = 3 * (m // 16)
    bX = 3 * max(1, m // 24)
    bY = 3 * n <= m <= 5 * n
    bv = 0
    bC = True
    bz = 1 << U
    bQ = bytes((10,))
    G = P = 0
    bD = len(J)
    bq = None
    while G < bP:
        h = P + 16384
        if h < bD:
            h = J.rfind(bQ, P, h) + 1
            if h <= P:
                h = J.find(bQ, P) + 1 or bD
        ar = J[P:h].split()
        if bq:
            ar[:0] = bq
            bq = None
        K = bP - G
        aP = len(ar)
        if aP >= K:
            if X is None:
                X = ar[K:]
                if h < bD:
                    X.extend(J[h:].split())
            del ar[K:]
            aP = K
        elif cL := aP % 3:
            aP -= cL
            bq = ar[aP:]
            del ar[aP:]
        if bv <= 1:
            bv += sum(z not in (b"0", b"1", b"2")
                                for z in ar[(2 - G) % bO::bO])
        if bY and bC:
            bC = all(len(z) <= 5
                                for z in ar[(2 - G) % bX::bX])
        aa = map(int, ar)
        for b, a, l in zip(aa, aa, aa):
            d[b].append(l * bz + a)
        del aa, ar
        G += aP
        P = h
    aw = 1 if bv <= 1 else 2 if bY and bC else 0
    return d, X, aw

'''


def E():
    global U, A, y, heapify, heappop, heappush
    if len(sys.argv) > 1:
        bM, by = sys.argv[1:]
    else:
        bx, = posix.listdir("/input")
        bM = "/input/" + bx
        by = "/output/" + bx[:-3] + ".out"

    with open(bM, "rb") as bL:
        n, m, q = map(int, bL.readline().split())
        J = bL.read()
    if not m:
        aB = iter(J.split())
        aS = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(aB, aB)])
        ce(by, aS)
        posix._exit(0)

    import gc

    gc.disable()
    U = (n - 1).bit_length()
    A = (1 << U) - 1
    y = 10**18 << U

    V = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and J.endswith(b"\n") and (
            (at := len(set(J[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(J[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and at <= 62
            and len(set(J[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        exec(cr, globals())
        V, aX, J, X = de(J, q)

    if V is None:
        X = None

    # Batch setup pays off on larger edge lists. A wide-weight workload
    # with many different query sources can favor the bulk split.
    if (m >= 16384 and (ae := J[:512].split()[2:-1:3])
            and ae.count(ae[0]) != len(ae)
            and (V is not None or q < m // 2 or max(map(len, ae)) <= 9
                 or len(set(J[-512:].rsplit(None, 64)[1::2])) <= 8)):
        exec(cw, globals())
        from _heapq import heapify, heappop, heappush
        d, X, aw = cG(n, m, J, X)
        l = None
        aW = False
        del J
    else:
        aK = 3 * m
        if V is None:
            C = J.split(None, aK)
            X = C.pop().split()
        else:
            C = J.split()
        del J
        # Byte equality certifies a uniform weight. Other spellings can use the heap.
        bk = C[2]
        l = None
        if bk == C[3 * (m // 2) + 2] == C[aK - 1]:
            ae = C[2:aK:3]
            if ae.count(bk) == m:
                l = int(bk)
            del ae
        # This sample selects a strategy. The heap also handles every larger weight.
        aW = l is None and n <= 128 and m <= 256 and q <= 128
        if l is not None:
            exec(cx, globals())
        elif not aW:
            from _heapq import heapify, heappop, heappush
        ah = (l is None and m >= 1024 and
                 sum(z not in (b"0", b"1", b"2")
                     for z in C[2:aK:3 * (m // 16)]) <= 1)
        aw = int(ah)
        if (l is None and not ah and 3 * n <= m <= 5 * n
                and all(len(z) <= 5
                        for z in C[2:aK:3 * max(1, m // 24)])):
            aw = 2
        bu = len(bk) <= 9 and len(C[aK - 1]) <= 9
        if l is not None:
            del C[2:aK:3]
        d = cF(n, map(int, C), l is not None, bu)
    # Finish query setup
    al = None
    if aW:
        ai = list(map(int, X))
        u = ai[::2]
        L = ai[1::2]
        exec(cu, globals())
        al = cD(d, u, L)
        if al is None:
            from _heapq import heapify, heappop, heappush
    if al is None:
        exec(cs, globals())
        if not aW:
            br = l is not None and l >= 1 << 30
            u, L = cT(X, V, q, br)
        al = cZ(d, q, u, L, l, aw)
    if V is None and len(al) >= 8192:
        aS = (b"%d" + b"\n%d" * (len(al) - 1)) % tuple(al)
    else:
        ab = map(str, al)
        if V is not None:
            ab = cV(ab, V, aX)
        aS = "\n".join(ab).encode()
    ce(by, aS)
    posix._exit(0)


if __name__ == "__main__":
    E()

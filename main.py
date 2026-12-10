import posix
import sys

bH = '''
def bZ(H, b):
    af = {}
    for e in H:
        a = e & A
        if a != b and e < af.get(a, y):
            af[a] = e
    return af.values()


def bz(H, b, E, c, av):
    v = A
    if not E and len(H) >= av:
        # A fresh distance array can record the best seed for each target.
        T = y
        ca = []
        for o in H:
            a = o & v
            bU = c[a]
            if o < bU:
                if bU is T:
                    ca.append(a)
                c[a] = o
        f = [c[a] for a in ca]
    else:
        f = [E + e for e in bZ(H, b)]
        for o in f:
            c[o & v] = o
    heapify(f)
    return f
'''


ce = '''
def cH(n, S, aj, bt):
    d = [[] for _ in range(n)]
    if aj:
        for b, a in zip(S, S):
            d[b].append(a)
    elif bt:
        bw = 1 << R
        for b, a, k in zip(S, S, S):
            d[b].append(k * bw + a)
    else:
        for b, a, k in zip(S, S, S):
            d[b].append((k << R) | a)
    return d


def cG(n, m, z, ay):
    global heapify, heappop, heappush
    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    bi = z[2]
    k = None
    if bi == z[3 * (m // 2) + 2] == z[ay - 1]:
        ae = z[2:ay:3]
        if ae.count(bi) == m:
            k = int(bi)
        del ae
    if k is not None:
        exec(cx, globals())
    else:
        from _heapq import heapify, heappop, heappush
    ak = False
    if k is None and m >= 1024:
        I = z[2:ay:3 * (m // 16)]
        ak = len(I) - I.count(b"0") - I.count(b"1") - I.count(b"2") <= 1
    ad = int(ak)
    if (k is None and not ak and 3 * n <= m <= 5 * n
            and max(map(len, z[2:ay:3 * max(1, m // 24)])) <= 5):
        ad = 2
    bt = len(bi) <= 9 and len(z[ay - 1]) <= 9
    if k is not None:
        del z[2:ay:3]
    d = cH(n, map(int, z), k is not None, bt)
    return d, k, ad
'''


cf = '''
def bs(d):
    T = y
    v = A
    ag = [T] * len(d)
    for b, H in enumerate(d):
        au = -1
        af = T
        for e in H:
            a = e & v
            if a == b:
                continue
            if a != au:
                if au != -1:
                    return None
                au = a
            if e < af:
                af = e
        ag[b] = af

    # Each exit must end at a sink or lead straight back to the source.
    for b, e in enumerate(ag):
        if e != T:
            aS = ag[e & v]
            if aS != T and (aS & v) != b:
                return None
    return ag


def cz(ag, r, L):
    T = y
    v = A
    ab = R
    return [0 if b == a else
            e >> ab if (e := ag[b]) != T and e & v == a else -1
            for b, a in zip(r, L)]

'''


cx = '''
def by(d, b, C, c, E, k):
    c[b] = E
    if not C or not d[b]:
        return

    bb = E + y
    if k == 0:
        bE = [b]
        while bE:
            g = bE.pop()
            C.discard(g)
            if not C:
                break
            for a in d[g]:
                if c[a] >= bb:
                    c[a] = E
                    bE.append(a)
    else:
        if not E and k >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            bf = [b]
            bJ = 0
            bI = 127
            for at, g in enumerate(bf):
                bl = c[g] + k
                for a in d[g]:
                    if c[a] >= bb:
                        c[a] = bl
                        bf.append(a)
                if at == bI:
                    C.difference_update(bf[bJ:])
                    if not C:
                        return
                    bJ = len(bf)
                    bI += 128
            return
        aJ = [b]
        bl = E + k
        while aJ and C:
            bQ = []
            for g in aJ:
                C.discard(g)
                if not C:
                    break
                for a in d[g]:
                    if c[a] >= bb:
                        c[a] = bl
                        bQ.append(a)
            aJ = bQ
            bl += k


def dj(d, l, k):
    h = {}
    n = len(d)
    if k >= 1 << 30 and n >= 4096 and len(l) > 1:
        for b, x in l.items():
            O = d[b]
            if x and len(O) == 1 and O[0] != b and O[0] in l:
                Q = O[0]
                # Every path from source to another vertex starts at successor.
                C = l[Q] | (x - {b})
                C.discard(Q)
                cb = h[Q] = [y] * n
                by(d, Q, C, cb, 0, k)
                c = h[b] = [y] * n
                for a in x:
                    J = cb[a]
                    if J != y:
                        c[a] = k + J
                c[b] = 0
                break
    for b, x in l.items():
        if b not in h:
            c = h[b] = [y] * n
            by(d, b, x, c, 0, k)
    return h
'''


aE = '''
bz = None


def aT(d, b, C, c, E, V, db=True):
    v = A
    B = E + b
    c[b] = B
    if not C or not d[b]:
        return

    bF = b + 1
    K = len(C)
    for a in C:
        V[a] = bF

    H = d[b]
    if len(H) >= 64:
        if bz is None:
            exec(bH, globals())
        f = bz(H, b, E, c, max(64, len(d) // 4))
    else:
        f = [B]

    while f:
        o = heappop(f)
        g = o & v
        if o != c[g]:
            continue
        if V[g] == bF:
            K -= 1
            if not K:
                break
        p = o - g
        for e in d[g]:
            a = e & v
            u = p + e
            if u < c[a]:
                c[a] = u
                if db:
                    aS = d[a]
                    if len(aS) <= 1 and V[a] != bF:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not aS:
                            continue
                        aY, = aS
                        u += aY - a
                        a = aY & v
                        if u >= c[a]:
                            continue
                        c[a] = u
                heappush(f, u)
'''


cm = '''
def cZ(d, b, C, c):
    bk = {a for a in C if not d[a]}
    C.difference_update(bk)
    c[b] = b
    f = []
    v = A
    H = d[b]
    if len(H) >= len(d) // 2:
        T = y
        for o in H:
            a = o & v
            if o < c[a]:
                c[a] = o
        for a, O in enumerate(d):
            if not O or a == b or c[a] == T:
                continue
            # A return to the source cannot improve any label.
            for e in O:
                if (e & v) != b:
                    f.append(c[a])
                    break
    else:
        exec(bH, globals())
        for o in bZ(H, b):
            a = o & v
            c[a] = o
            if d[a]:
                f.append(o)
    heapify(f)

    bj = None
    while f:
        if not C and bj is None:
            bj = max((c[a] >> R for a in bk), default=0)
        o = heappop(f)
        if bj is not None and o >> R >= bj:
            break
        g = o & A
        if o != c[g]:
            continue
        C.discard(g)
        if not C and not bk:
            break
        p = o ^ g
        for e in d[g]:
            a = e & A
            u = p + e
            if u < c[a]:
                c[a] = u
                if d[a]:
                    heappush(f, u)
'''




cp = '''
def br(d):
    # A nondecreasing prefix is a shortest-path potential if every arc
    # respects it and every consecutive step has a tight edge.
    c = [y] * len(d)
    aF = c.copy()
    v = A
    p = 0
    for g, H in enumerate(d):
        o = p + g
        if o > aF[g]:
            return None
        c[g] = o
        az = y
        Q = g + 1
        for e in H:
            a = e & v
            if a == Q:
                if e < az:
                    az = e
            elif a > Q:
                u = p + e
                if u < aF[a]:
                    aF[a] = u
        if az == y and Q < len(d):
            return None
        p += az - Q
    return c


'''


ct = '''
def da(d, w, de):
    c = [y] * len(d)
    aO = [0] * len(d)
    c[w] = w
    f = [w]
    while f:
        o = heappop(f)
        g = o & A
        if o != c[g]:
            continue
        p = o ^ g
        v = aO[g] | de.get(g, 0)
        aO[g] = v
        for e in d[g]:
            a = e & A
            u = p + e
            if u < c[a]:
                c[a] = u
                aO[a] = v
                heappush(f, u)
    return c, aO


def cD(d, l, w, h, V):
    ab = {b: 1 << i for i, b in enumerate(l) if b != w}
    aG = None
    if w == 0 and len(d[0]) < 16 and any(e & A == 1 for e in d[0]):
        exec(cp, globals())
        aG = br(d)
    if aG is None:
        aA, aO = da(d, w, ab)
    else:
        aA = aG
    h[w] = aA
    del l[w]
    for b, x in l.items():
        c = [y] * len(d)
        U = ab[b]
        if aG is None:
            be = {a for a in x if aO[a] & U}
        else:
            be = {a for a in x if a >= b}
        aT(d, b, x - be, c, 0, V)
        # A suffix of a shortest path is itself shortest.
        E = aA[b] & ~A
        for a in be:
            c[a] = aA[a] - E
        h[b] = c
    return h
'''


cl = '''
def cQ(d, l):
    v = A
    T = y
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & v) <= b:
                return None

    h = {}
    for b, x in l.items():
        c = h[b] = [T] * len(d)
        c[b] = b
        N = max(x, default=b)
        if N <= b or not d[b]:
            continue
        B = N
        for e in d[b]:
            a = e & v
            if e < c[a]:
                c[a] = e
                if a < B:
                    B = a
        for g in range(B, N):
            o = c[g]
            if o != T:
                p = o - g
                for e in d[g]:
                    a = e & v
                    u = p + e
                    if u < c[a]:
                        c[a] = u
    return h
'''


ck = '''
def cR(d, l):
    v = A
    T = y
    N = 1 + max(max(x, default=b) for b, x in l.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for g in range(N, len(d)):
        for e in d[g]:
            if e & v < N:
                return None
    h = {}
    for b, x in l.items():
        c = h[b] = [T] * len(d)
        c[b] = b
        if b >= N or not x:
            continue
        B = N
        for e in d[b]:
            a = e & v
            if a <= b:
                return None
            if e < c[a]:
                c[a] = e
                if a < B:
                    B = a
        for g in range(B, N):
            o = c[g]
            if o != T:
                p = o - g
                for e in d[g]:
                    a = e & v
                    if a <= g:
                        return None
                    u = p + e
                    if u < c[a]:
                        c[a] = u
    return h

'''


cn = '''
def cy(d, l):
    h = {}
    ab = R
    v = A
    w = ap = None
    for b in l:
        if len(d[b]) > 32:
            continue
        for e in d[b]:
            a = e & v
            if (a != b and e >> ab <= 1 and a in l
                    and len(d[a]) <= 32 and b in d[a]):
                w, ap = b, a
                break
        if ap is not None:
            break
    if ap is not None:
        l = {w: l[w], **l}
    for b, x in l.items():
        if b in h:
            continue
        c = h[b] = [y] * len(d)
        c[b] = 0
        K = len(x)
        if not K:
            continue
        V = [False] * len(d)
        for a in x:
            V[a] = True
        aP = ([b], [], [])
        aR = []
        p = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while K:
            aH, bC, aZ = aP
            cN = (aH.append, bC.append, aZ.append)
            while aR and aR[0] >> ab <= p:
                aH.append(heappop(aR) & v)
            for g in aH:
                if c[g] != p:
                    continue
                if V[g]:
                    K -= 1
                    if not K:
                        break
                for e in d[g]:
                    a = e & v
                    k = e >> ab
                    u = p + k
                    if u < c[a]:
                        c[a] = u
                        try:
                            cN[k](a)
                        except IndexError:
                            heappush(aR, (u << ab) | a)
            aH.clear()
            if bC or aZ:
                aP = (bC, aZ, aH)
                p += 1
            elif aR:
                p = aR[0] >> ab
            else:
                break
        # Reuse only after the ordinary root search has exhausted its frontier.
        if b == w and K:
            aA = h[w]
            if not aA[ap]:
                h[ap] = aA
            else:
                # The direct arcs give d(root, partner) = 1 and d(partner, root) = 0.
                # A partner path improves on the root label iff every edge is tight.
                c = h[ap] = aA.copy()
                c[ap] = 0
                bV = [ap]
                for g in bV:
                    p = aA[g]
                    for e in d[g]:
                        a = e & v
                        u = p + (e >> ab)
                        # A root relaxation cannot beat the certified root
                        # label, so it cannot revisit an already lowered one.
                        if u == c[a]:
                            c[a] = u - 1
                            bV.append(a)
    return h
'''


cv = '''
def cF(d, aM, b, a):
    cS = (d, aM)
    bg = ([y] * len(d), [y] * len(d))
    bg[0][b] = b
    bg[1][a] = a
    aL = ([b], [a])
    af = y
    aw = 1024
    while aL[0] and aL[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((aL[0][0] >> R) + (aL[1][0] >> R)
                >= af >> R):
            return af
        bc = len(aL[0]) > len(aL[1])
        f = aL[bc]
        c = bg[bc]
        bT = bg[not bc]
        o = heappop(f)
        g = o & A
        if o != c[g]:
            continue
        aw -= 1
        if not aw:
            return None
        p = o - g
        for e in cS[bc][g]:
            au = e & A
            u = p + e
            if u < c[au]:
                c[au] = u
                heappush(f, u)
                bS = bT[au]
                if bS != y:
                    bM = u + bS - 2 * au
                    if bM < af:
                        af = bM
    return af


def dh(d, l):
    # Nearby targets often settle before building a reverse graph would pay off.
    bR = 0
    for b, x in l.items():
        cT = {e & A for e in d[b]}
        bR += len(x - cT)
    if bR < 8:
        return None

    aM = [[] for _ in d]
    for b, O in enumerate(d):
        for e in O:
            a = e & A
            aM[a].append(e - a + b)

    h = {}
    V = [0] * len(d)
    an = False
    for b, x in l.items():
        c = h[b] = [y] * len(d)
        c[b] = b
        for a in x:
            J = cF(d, aM, b, a)
            if J is None:
                if not an:
                    exec(aE, globals())
                    an = True
                c = h[b] = [y] * len(d)
                aT(d, b, x, c, 0, V)
                break
            if J != y:
                c[a] = J + a
    return h
'''


ci = '''
def cL(d, l):
    h = {}
    # Drain every improvement in a 128-distance block before advancing.
    aB = R + 7
    v = A
    cJ = 1 << (R + 17)
    an = False
    for b, x in l.items():
        c = h[b] = [cJ] * len(d)
        c[b] = b
        if not x:
            continue
        C = bytearray(len(d))
        for a in x:
            C[a] = 1
        K = len(x)
        aP = [[] for _ in range(1024)]
        aP[0].append(b)
        for O in aP:
            for o in O:
                g = o & v
                if o != c[g]:
                    continue
                if C[g]:
                    C[g] = 0
                    K -= 1
                p = o - g
                for e in d[g]:
                    a = e & v
                    u = p + e
                    if u < c[a]:
                        c[a] = u
                        aP[u >> aB].append(u)
            if not K:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if K:
            if not an:
                exec(aE, globals())
                an = True
            c = h[b] = [y] * len(d)
            aT(d, b, x, c, 0, [0] * len(d))
    return h
'''


cd = '''
def bY(d, b, c):
    v = A
    Z = heappop
    aq = heappush
    c[b] = b
    f = [b]
    # Bound speculative forwarding across the whole search. Once the budget
    # is spent, later improvements go through the heap in distance order.
    K = len(d)
    while f:
        o = Z(f)
        g = o & v
        if o is not c[g]:
            continue
        H = d[g]
        p = o - g
        for e in H:
            a = e & v
            u = p + e
            while u < c[a]:
                c[a] = u
                O = d[a]
                if len(O) != 1 or not K:
                    if O:
                        aq(f, u)
                    break
                K -= 1
                aY, = O
                u += aY - a
                a = aY & v
'''


cq = '''
def cV(d, l, w, aX):
    n = len(d)
    P = w if aX == 1 else n - 1 - w
    ao = list(range(n))
    if aX == -1:
        ao.reverse()
    ao = ao[P:] + ao[:P]
    bn = list(range(n - P, n)) + list(range(n - P))
    if aX == -1:
        bn.reverse()
    c = [y] * n
    aF = c.copy()
    v = A
    p = 0
    for aa, g in enumerate(ao):
        o = p + g
        if o > aF[g]:
            return None
        c[g] = o
        bo = aa + 1
        if bo == n:
            break
        az = y
        for e in d[g]:
            a = e & v
            cc = bn[a]
            if cc == bo:
                if e < az:
                    az = e
            elif cc > bo:
                u = p + e
                if u < aF[a]:
                    aF[a] = u
        if az == y:
            return None
        p += az - ao[bo]

    h = {w: c}
    an = False
    for b, x in l.items():
        if b == w:
            continue
        df = bn[b]
        aK = {a for a in x if bn[a] < df}
        bD = h[b] = [y] * n
        if aK:
            if not an:
                exec(aE, globals())
                V = [0] * n
                an = True
            aT(d, b, aK, bD, 0, V)
        bD[b] = b
        E = c[b] - b
        for a in x - aK:
            bD[a] = c[a] - E
    return h
'''


ch = '''
def dg(d, l, w):
    K = set(l)
    K.remove(w)
    M = {w}
    ai = [w]
    aw = 32
    for g in ai:
        for e in d[g]:
            if not aw:
                return False
            aw -= 1
            a = e & A
            if a not in M:
                M.add(a)
                K.discard(a)
                if not K:
                    return True
                ai.append(a)
    return False


def cK(d, l, cM):
    av = max(64, len(d) // 4)
    if len(d) >= 4096 and 2 <= len(l) <= 8 and min(map(len, l.values()), default=128) >= 128:
        n = len(d)
        for w in l:
            Q = (w - 1) % n
            if (Q in l and len(d[w]) <= 32
                    and max([(w - b) % n for b in l]) < len(l)
                    and Q in [e & A for e in d[w]]):
                exec(cq, globals())
                h = cV(d, l, w, -1)
                if h is not None:
                    return h
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for g in l:
            if min([e & A for e in d[g][:8]], default=g + 1) <= g:
                break
        else:
            if (len(l) > 1
                    and max(map(len, map(d.__getitem__, l))) >= av
                    and min(map(len, l.values()), default=128) >= 128):
                exec(ck, globals())
                h = cR(d, l)
            else:
                exec(cl, globals())
                h = cQ(d, l)
            if h is not None:
                return h
    an = False
    h = {}
    if 2 <= len(l) <= 8 and min(map(len, l.values()), default=128) >= 128:
        w = min(l)
        if dg(d, l, w):
            exec(ct, globals())
            exec(aE, globals())
            V = [0] * len(d)
            return cD(d, l, w, h, V)

    bd = len(d) >= 4096 and len(l) >= 3 and max(map(len, map(d.__getitem__, l))) < 64
    for b, x in l.items():
        c = h[b] = [y] * len(d)
        H = d[b]
        if (x and len(l) == 1 and len(H) >= av
                and [not d[e & A] for e in H].count(True) * 2 >= len(H)):
            exec(cm, globals())
            cZ(d, b, x, c)
        elif (len(d) >= 4096 and len(H) < 64
              and (3 * len(x) >= len(d)
                   or bd and 5 * len(x) >= len(d))):
            if "bY" not in globals():
                exec(cd, globals())
            bY(d, b, c)
        else:
            if not an:
                exec(aE, globals())
                an = True
                V = [0] * len(d)
            aT(d, b, x, c, 0, V, not cM)
    return h
'''

co = '''
def cB(d, r, L, k, aB):
    al = [-1] * len(r)
    l = {}
    for at, (b, a) in enumerate(zip(r, L)):
        if b == a:
            al[at] = 0
        else:
            l.setdefault(b, []).append((a, at))

    if k is None and len(d) >= 8192 and len(l) >= 64 and len(r) <= 4096:
        I = range(0, len(r), max(1, len(r) // 16))
        if sum(abs(r[i] - L[i]) > 256 for i in I) * 2 >= len(I):
            exec(cg, globals())
            cP(d, l)

    if k is None and l:
        exec(aE, globals())
    c = [y] * len(d)
    V = [0] * len(d) if k is None else None
    E = 0
    for b, x in l.items():
        C = {a for a, _ in x}
        # Labels from earlier searches lie above the current distance window.
        E -= y
        if k is None:
            aT(d, b, C, c, E, V)
        else:
            by(d, b, C, c, E, k)
        bb = E + y
        for a, at in x:
            J = c[a]
            if J < bb:
                al[at] = (J - E) >> aB
    return al
'''


cg = '''
def cP(d, l):
    v = A
    for g in range(0, len(d), max(1, len(d) // 32)):
        if any(abs((e & v) - g) > 256 for e in d[g]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    aC = []
    P = j = 0
    for g, O in enumerate(d):
        for e in O:
            a = e & v
            if a > j:
                j = a
            elif a < P:
                while aC and aC[-1] > a:
                    aC.pop()
                P = aC[-1] if aC else 0
        if g == j:
            P = j = g + 1
            aC.append(P)
    if len(aC) == 1:
        return
    aW = [0] * len(d)
    for at, N in enumerate(aC):
        P = aC[at - 1] if at else 0
        aW[P:N] = [at] * (N - P)
    for b, x in list(l.items()):
        ba = [(a, G) for a, G in x
                 if aW[a] == aW[b]]
        if ba:
            l[b] = ba
        else:
            del l[b]

'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
cj = '''
def cA(d, r, L, ax, k, ad):
    aB = R if k is None else 0
    if len(ax) == 1:
        b = next(iter(ax))
        x = set(L)
        x.discard(b)
        l = {b: x}
    else:
        l = {b: set() for b in ax}
        for b, a in zip(r, L):
            l[b].add(a)
        for b, x in l.items():
            x.discard(b)

    if k is not None:
        h = dj(d, l, k)
    elif ad == 1:
        exec(cn, globals())
        h = cy(d, l)
        aB = 0
    elif ad == 2 and min(map(len, l.values()), default=128) >= 128:
        exec(ci, globals())
        h = cL(d, l)
    else:
        h = None
        if (len(d) >= 1024 and 2 <= len(l) <= 8
                and 8 <= sum(map(len, l.values())) <= 64):
            exec(cv, globals())
            h = dh(d, l)
        if h is None:
            exec(ch, globals())
            h = cK(d, l, ad == 2)
    if len(h) == 1:
        c = next(iter(h.values()))
        return [-1 if (J := c[a]) == y else J >> aB
                for a in L]
    return [-1 if (J := h[b][a]) == y else J >> aB
            for b, a in zip(r, L)]
'''


cs = '''
def cW(ac, W, q, bq):
    r = None
    if W is None and q >= 8192:
        I = ac[:64:2]
        B = I[0]
        bx = len(set(I))
        if bx <= 4 and (not bq or bx == 1):
            bh = ac[::2]
            if bx == 1 and B == bh[-1] and bh.count(B) == q:
                r = [int(B)] * q
            elif not bq:
                cU = {aI: int(aI) for aI in set(I)}
                try:
                    r = list(map(cU.__getitem__, bh))
                except KeyError:
                    # A source absent from the sample can appear later.
                    pass
            if r is not None:
                L = list(map(int, ac[1::2]))
            del bh
    if r is None:
        ah = list(map(int, ac))
        r = ah[::2]
        L = ah[1::2]
    return r, L


def cC(d, r, L, ax, k, ad):
    if len(ax) <= 8:
        exec(cj, globals())
        return cA(d, r, L, ax, k, ad)
    aB = R if k is None else 0
    exec(co, globals())
    return cB(d, r, L, k, aB)


def dc(d, q, r, L, k, ad):
    ax = set(r)
    if k is None and q >= 1024 and len(ax) * 4 >= len(d):
        exec(cf, globals())
        ag = bs(d)
        if ag is not None:
            return cz(ag, r, L)
    return cC(d, r, L, ax, k, ad)
'''


def bG(Y, aQ):
    with open(Y, "wb") as X:
        X.write(aQ)


cu = '''
def dd(n, m, F):
    z = F.split()
    d = [[] for _ in range(n)]
    S = map(int, z[:3 * m])
    for b, a, k in zip(S, S, S):
        d[b].append((k << R) | a)
    ah = list(map(int, z[3 * m:]))
    return cE(d, ah[::2], ah[1::2])


def cE(d, r, L):
    h = {}
    v = A
    ab = R
    T = y
    aw = 4096
    for b in set(r):
        c = h[b] = [T] * len(d)
        c[b] = b
        aV = [b]
        for o in aV:
            g = o & v
            if o != c[g]:
                continue
            H = d[g]
            aw -= len(H) + 1
            if aw < 0:
                return None
            p = o - g
            for e in H:
                a = e & v
                u = p + e
                if u < c[a]:
                    c[a] = u
                    aV.append(u)
    return [-1 if (J := h[b][a]) == T else J >> ab
            for b, a in zip(r, L)]
'''


cr = '''
def di(F, q):
    W = F.rsplit(bytes((10,)), q + 1)
    F = W.pop(0)
    W.pop()
    aU = dict.fromkeys(W)
    return W, aU, F, b" ".join(aU).split()


def cY(X, W, aU):
    cX = dict(zip(aU, X))
    return map(cX.__getitem__, W)
'''


cw = '''
def cI(n, m, F, ac):
    d = [[] for _ in range(n)]
    bO = 3 * m
    bN = 3 * (m // 16)
    bW = 3 * max(1, m // 24)
    bX = 3 * n <= m <= 5 * n
    bu = 0
    bA = True
    bw = 1 << R
    bP = bytes((10,))
    E = P = 0
    bB = len(F)
    bp = None
    while E < bO:
        j = P + 16384
        if j < bB:
            j = F.rfind(bP, P, j) + 1
            if j <= P:
                j = F.find(bP, P) + 1 or bB
        ar = F[P:j].split()
        if bp:
            ar[:0] = bp
            bp = None
        K = bO - E
        aN = len(ar)
        if aN >= K:
            if ac is None:
                ac = ar[K:]
                if j < bB:
                    ac.extend(F[j:].split())
            del ar[K:]
            aN = K
        elif cO := aN % 3:
            aN -= cO
            bp = ar[aN:]
            del ar[aN:]
        if bu <= 1:
            I = ar[(2 - E) % bN::bN]
            bu += len(I) - I.count(b"0") - I.count(b"1") - I.count(b"2")
        if bX and bA:
            I = ar[(2 - E) % bW::bW]
            bA = max(map(len, I), default=0) <= 5
        S = map(int, ar)
        for b, a, k in zip(S, S, S):
            d[b].append(k * bw + a)
        del S, ar
        E += aN
        P = j
    ad = 1 if bu <= 1 else 2 if bX and bA else 0
    return d, ac, ad

'''


def D():
    global R, A, y, heapify, heappop, heappush
    if len(sys.argv) > 1:
        bL, bm = sys.argv[1:]
    else:
        bv, = posix.listdir("/input")
        bL = "/input/" + bv
        bm = "/output/" + bv[:-3] + ".out"

    with open(bL, "rb") as bK:
        n, m, q = map(int, bK.readline().split())
        F = bK.read()
    if not m:
        aD = iter(F.split())
        aQ = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(aD, aD)])
        bG(bm, aQ)
        posix._exit(0)

    import gc

    gc.disable()
    R = (n - 1).bit_length()
    A = (1 << R) - 1
    y = 10**18 << R

    if n <= 128 and m <= 256 and q <= 128:
        exec(cu, globals())
        al = dd(n, m, F)
        if al is not None:
            bG(bm, "\n".join(map(str, al)).encode())
            posix._exit(0)

    W = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and F.endswith(b"\n") and (
            (am := len(set(F[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(F[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and am <= 62
            and len(set(F[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        exec(cr, globals())
        W, aU, F, ac = di(F, q)

    if W is None:
        ac = None

    # Batch setup pays off on larger edge lists. A wide-weight workload
    # with many different query sources can favor the bulk split.
    if (m >= 16384 and (ae := F[:512].split()[2:-1:3])
            and ae.count(ae[0]) != len(ae)
            and (W is not None or q < m // 2 or max(map(len, ae)) <= 9
                 or len(set(F[-512:].rsplit(None, 64)[1::2])) <= 8)):
        exec(cw, globals())
        from _heapq import heapify, heappop, heappush
        d, ac, ad = cI(n, m, F, ac)
        k = None
        del F
    else:
        ay = 3 * m
        if W is None:
            z = F.split(None, ay)
            ac = z.pop().split()
        else:
            z = F.split()
        del F
        exec(ce, globals())
        d, k, ad = cG(n, m, z, ay)
    exec(cs, globals())
    bq = k is not None and k >= 1 << 30
    r, L = cW(ac, W, q, bq)
    al = dc(d, q, r, L, k, ad)
    if W is None and len(al) >= 8192:
        aQ = (b"%d" + b"\n%d" * (len(al) - 1)) % tuple(al)
    else:
        X = map(str, al)
        if W is not None:
            X = cY(X, W, aU)
        aQ = "\n".join(X).encode()
    bG(bm, aQ)
    posix._exit(0)


if __name__ == "__main__":
    D()

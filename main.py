import posix
import sys

cc = '''
def cF(n, S, aj, bt):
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


def cE(n, m, z, ax):
    global heapify, heappop, heappush
    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    bi = z[2]
    k = None
    if bi == z[3 * (m // 2) + 2] == z[ax - 1]:
        ae = z[2:ax:3]
        if ae.count(bi) == m:
            k = int(bi)
        del ae
    if k is not None:
        exec(cv, globals())
    else:
        from _heapq import heapify, heappop, heappush
    ak = False
    if k is None and m >= 1024:
        G = z[2:ax:3 * (m // 16)]
        ak = len(G) - G.count(b"0") - G.count(b"1") - G.count(b"2") <= 1
    ad = int(ak)
    if (k is None and not ak and 3 * n <= m <= 5 * n
            and max(map(len, z[2:ax:3 * max(1, m // 24)])) <= 5):
        ad = 2
    bt = len(bi) <= 9 and len(z[ax - 1]) <= 9
    if k is not None:
        del z[2:ax:3]
    d = cF(n, map(int, z), k is not None, bt)
    return d, k, ad
'''


cd = '''
def bs(d):
    T = y
    x = A
    ag = [T] * len(d)
    for b, J in enumerate(d):
        au = -1
        af = T
        for e in J:
            a = e & x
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
            aS = ag[e & x]
            if aS != T and (aS & x) != b:
                return None
    return ag


def cx(ag, r, L):
    T = y
    x = A
    ab = R
    return [0 if b == a else
            e >> ab if (e := ag[b]) != T and e & x == a else -1
            for b, a in zip(r, L)]

'''


cv = '''
def by(d, b, C, c, H, k):
    c[b] = H
    if not C or not d[b]:
        return

    bb = H + y
    if k == 0:
        bD = [b]
        while bD:
            f = bD.pop()
            C.discard(f)
            if not C:
                break
            for a in d[f]:
                if c[a] >= bb:
                    c[a] = H
                    bD.append(a)
    else:
        if not H and k >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            bf = [b]
            bH = 0
            bG = 127
            for at, f in enumerate(bf):
                bl = c[f] + k
                for a in d[f]:
                    if c[a] >= bb:
                        c[a] = bl
                        bf.append(a)
                if at == bG:
                    C.difference_update(bf[bH:])
                    if not C:
                        return
                    bH = len(bf)
                    bG += 128
            return
        aJ = [b]
        bl = H + k
        while aJ and C:
            bO = []
            for f in aJ:
                C.discard(f)
                if not C:
                    break
                for a in d[f]:
                    if c[a] >= bb:
                        c[a] = bl
                        bO.append(a)
            aJ = bO
            bl += k


def dh(d, l, k):
    h = {}
    n = len(d)
    if k >= 1 << 30 and n >= 4096 and len(l) > 1:
        for b, w in l.items():
            O = d[b]
            if w and len(O) == 1 and O[0] != b and O[0] in l:
                Q = O[0]
                # Every path from source to another vertex starts at successor.
                C = l[Q] | (w - {b})
                C.discard(Q)
                bZ = h[Q] = [y] * n
                by(d, Q, C, bZ, 0, k)
                c = h[b] = [y] * n
                for a in w:
                    I = bZ[a]
                    if I != y:
                        c[a] = k + I
                c[b] = 0
                break
    for b, w in l.items():
        if b not in h:
            c = h[b] = [y] * n
            by(d, b, w, c, 0, k)
    return h
'''


aD = '''
def bX(J, b):
    af = {}
    for e in J:
        a = e & A
        if a != b and e < af.get(a, y):
            af[a] = e
    return af.values()


def aT(d, b, C, c, H, V, cZ=True):
    x = A
    B = H + b
    c[b] = B
    if not C or not d[b]:
        return

    bE = b + 1
    K = len(C)
    for a in C:
        V[a] = bE

    J = d[b]
    if not H and len(J) >= max(64, len(d) // 4):
        # A fresh distance array can record the best seed for each target.
        T = y
        bY = []
        for o in J:
            a = o & x
            bS = c[a]
            if o < bS:
                if bS is T:
                    bY.append(a)
                c[a] = o
        g = [c[a] for a in bY]
        heapify(g)
    elif len(J) >= 64:
        g = [H + e for e in bX(J, b)]
        for o in g:
            c[o & x] = o
        heapify(g)
    else:
        g = [B]

    while g:
        o = heappop(g)
        f = o & x
        if o != c[f]:
            continue
        if V[f] == bE:
            K -= 1
            if not K:
                break
        p = o - f
        for e in d[f]:
            a = e & x
            u = p + e
            if u < c[a]:
                c[a] = u
                if cZ:
                    aS = d[a]
                    if len(aS) <= 1 and V[a] != bE:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not aS:
                            continue
                        aY, = aS
                        u += aY - a
                        a = aY & x
                        if u >= c[a]:
                            continue
                        c[a] = u
                heappush(g, u)
'''


ck = '''
def cX(d, b, C, c):
    bk = {a for a in C if not d[a]}
    C.difference_update(bk)
    c[b] = b
    g = []
    x = A
    J = d[b]
    if len(J) >= len(d) // 2:
        T = y
        for o in J:
            a = o & x
            if o < c[a]:
                c[a] = o
        for a, O in enumerate(d):
            if not O or a == b or c[a] == T:
                continue
            # A return to the source cannot improve any label.
            for e in O:
                if (e & x) != b:
                    g.append(c[a])
                    break
    else:
        for o in bX(J, b):
            a = o & x
            c[a] = o
            if d[a]:
                g.append(o)
    heapify(g)

    bj = None
    while g:
        if not C and bj is None:
            bj = max((c[a] >> R for a in bk), default=0)
        o = heappop(g)
        if bj is not None and o >> R >= bj:
            break
        f = o & A
        if o != c[f]:
            continue
        C.discard(f)
        if not C and not bk:
            break
        p = o ^ f
        for e in d[f]:
            a = e & A
            u = p + e
            if u < c[a]:
                c[a] = u
                if d[a]:
                    heappush(g, u)
'''




cn = '''
def br(d):
    # A nondecreasing prefix is a shortest-path potential if every arc
    # respects it and every consecutive step has a tight edge.
    c = [y] * len(d)
    aE = c.copy()
    x = A
    p = 0
    for f, J in enumerate(d):
        o = p + f
        if o > aE[f]:
            return None
        c[f] = o
        ay = y
        Q = f + 1
        for e in J:
            a = e & x
            if a == Q:
                if e < ay:
                    ay = e
            elif a > Q:
                u = p + e
                if u < aE[a]:
                    aE[a] = u
        if ay == y and Q < len(d):
            return None
        p += ay - Q
    return c


'''


cr = '''
def cY(d, v, dc):
    c = [y] * len(d)
    aO = [0] * len(d)
    c[v] = v
    g = [v]
    while g:
        o = heappop(g)
        f = o & A
        if o != c[f]:
            continue
        p = o ^ f
        x = aO[f] | dc.get(f, 0)
        aO[f] = x
        for e in d[f]:
            a = e & A
            u = p + e
            if u < c[a]:
                c[a] = u
                aO[a] = x
                heappush(g, u)
    return c, aO


def cB(d, l, v, h, V):
    ab = {b: 1 << i for i, b in enumerate(l) if b != v}
    aF = None
    if v == 0 and len(d[0]) < 16 and any(e & A == 1 for e in d[0]):
        exec(cn, globals())
        aF = br(d)
    if aF is None:
        az, aO = cY(d, v, ab)
    else:
        az = aF
    h[v] = az
    del l[v]
    for b, w in l.items():
        c = [y] * len(d)
        U = ab[b]
        if aF is None:
            be = {a for a in w if aO[a] & U}
        else:
            be = {a for a in w if a >= b}
        aT(d, b, w - be, c, 0, V)
        # A suffix of a shortest path is itself shortest.
        H = az[b] & ~A
        for a in be:
            c[a] = az[a] - H
        h[b] = c
    return h
'''


cj = '''
def cO(d, l):
    x = A
    T = y
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & x) <= b:
                return None

    h = {}
    for b, w in l.items():
        c = h[b] = [T] * len(d)
        c[b] = b
        N = max(w, default=b)
        if N <= b or not d[b]:
            continue
        B = N
        for e in d[b]:
            a = e & x
            if e < c[a]:
                c[a] = e
                if a < B:
                    B = a
        for f in range(B, N):
            o = c[f]
            if o != T:
                p = o - f
                for e in d[f]:
                    a = e & x
                    u = p + e
                    if u < c[a]:
                        c[a] = u
    return h
'''


ci = '''
def cP(d, l):
    x = A
    T = y
    N = 1 + max(max(w, default=b) for b, w in l.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for f in range(N, len(d)):
        for e in d[f]:
            if e & x < N:
                return None
    h = {}
    for b, w in l.items():
        c = h[b] = [T] * len(d)
        c[b] = b
        if b >= N or not w:
            continue
        B = N
        for e in d[b]:
            a = e & x
            if a <= b:
                return None
            if e < c[a]:
                c[a] = e
                if a < B:
                    B = a
        for f in range(B, N):
            o = c[f]
            if o != T:
                p = o - f
                for e in d[f]:
                    a = e & x
                    if a <= f:
                        return None
                    u = p + e
                    if u < c[a]:
                        c[a] = u
    return h

'''


cl = '''
def cw(d, l):
    h = {}
    ab = R
    x = A
    v = ap = None
    for b in l:
        if len(d[b]) > 32:
            continue
        for e in d[b]:
            a = e & x
            if (a != b and e >> ab <= 1 and a in l
                    and len(d[a]) <= 32 and b in d[a]):
                v, ap = b, a
                break
        if ap is not None:
            break
    if ap is not None:
        l = {v: l[v], **l}
    for b, w in l.items():
        if b in h:
            continue
        c = h[b] = [y] * len(d)
        c[b] = 0
        K = len(w)
        if not K:
            continue
        V = [False] * len(d)
        for a in w:
            V[a] = True
        aP = ([b], [], [])
        aR = []
        p = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while K:
            aH, bB, aZ = aP
            cL = (aH.append, bB.append, aZ.append)
            while aR and aR[0] >> ab <= p:
                aH.append(heappop(aR) & x)
            for f in aH:
                if c[f] != p:
                    continue
                if V[f]:
                    K -= 1
                    if not K:
                        break
                for e in d[f]:
                    a = e & x
                    k = e >> ab
                    u = p + k
                    if u < c[a]:
                        c[a] = u
                        try:
                            cL[k](a)
                        except IndexError:
                            heappush(aR, (u << ab) | a)
            aH.clear()
            if bB or aZ:
                aP = (bB, aZ, aH)
                p += 1
            elif aR:
                p = aR[0] >> ab
            else:
                break
        # Reuse only after the ordinary root search has exhausted its frontier.
        if b == v and K:
            az = h[v]
            if not az[ap]:
                h[ap] = az
            else:
                # The direct arcs give d(root, partner) = 1 and d(partner, root) = 0.
                # A partner path improves on the root label iff every edge is tight.
                c = h[ap] = az.copy()
                c[ap] = 0
                bT = [ap]
                for f in bT:
                    p = az[f]
                    for e in d[f]:
                        a = e & x
                        u = p + (e >> ab)
                        # A root relaxation cannot beat the certified root
                        # label, so it cannot revisit an already lowered one.
                        if u == c[a]:
                            c[a] = u - 1
                            bT.append(a)
    return h
'''


ct = '''
def cD(d, aM, b, a):
    cQ = (d, aM)
    bg = ([y] * len(d), [y] * len(d))
    bg[0][b] = b
    bg[1][a] = a
    aL = ([b], [a])
    af = y
    av = 1024
    while aL[0] and aL[1]:
        # The sum of the frontier minima bounds any path still to discover.
        if ((aL[0][0] >> R) + (aL[1][0] >> R)
                >= af >> R):
            return af
        bc = len(aL[0]) > len(aL[1])
        g = aL[bc]
        c = bg[bc]
        bR = bg[not bc]
        o = heappop(g)
        f = o & A
        if o != c[f]:
            continue
        av -= 1
        if not av:
            return None
        p = o - f
        for e in cQ[bc][f]:
            au = e & A
            u = p + e
            if u < c[au]:
                c[au] = u
                heappush(g, u)
                bQ = bR[au]
                if bQ != y:
                    bK = u + bQ - 2 * au
                    if bK < af:
                        af = bK
    return af


def df(d, l):
    # Nearby targets often settle before building a reverse graph would pay off.
    bP = 0
    for b, w in l.items():
        cR = {e & A for e in d[b]}
        bP += len(w - cR)
    if bP < 8:
        return None

    aM = [[] for _ in d]
    for b, O in enumerate(d):
        for e in O:
            a = e & A
            aM[a].append(e - a + b)

    h = {}
    V = [0] * len(d)
    an = False
    for b, w in l.items():
        c = h[b] = [y] * len(d)
        c[b] = b
        for a in w:
            I = cD(d, aM, b, a)
            if I is None:
                if not an:
                    exec(aD, globals())
                    an = True
                c = h[b] = [y] * len(d)
                aT(d, b, w, c, 0, V)
                break
            if I != y:
                c[a] = I + a
    return h
'''


cg = '''
def cJ(d, l):
    h = {}
    # Drain every improvement in a 128-distance block before advancing.
    aA = R + 7
    x = A
    cH = 1 << (R + 17)
    an = False
    for b, w in l.items():
        c = h[b] = [cH] * len(d)
        c[b] = b
        if not w:
            continue
        C = bytearray(len(d))
        for a in w:
            C[a] = 1
        K = len(w)
        aP = [[] for _ in range(1024)]
        aP[0].append(b)
        for O in aP:
            for o in O:
                f = o & x
                if o != c[f]:
                    continue
                if C[f]:
                    C[f] = 0
                    K -= 1
                p = o - f
                for e in d[f]:
                    a = e & x
                    u = p + e
                    if u < c[a]:
                        c[a] = u
                        aP[u >> aA].append(u)
            if not K:
                break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if K:
            if not an:
                exec(aD, globals())
                an = True
            c = h[b] = [y] * len(d)
            aT(d, b, w, c, 0, [0] * len(d))
    return h
'''


cb = '''
def bW(d, b, c):
    x = A
    Z = heappop
    aq = heappush
    c[b] = b
    g = [b]
    # Bound speculative forwarding across the whole search. Once the budget
    # is spent, later improvements go through the heap in distance order.
    K = len(d)
    while g:
        o = Z(g)
        f = o & x
        if o is not c[f]:
            continue
        J = d[f]
        p = o - f
        for e in J:
            a = e & x
            u = p + e
            while u < c[a]:
                c[a] = u
                O = d[a]
                if len(O) != 1 or not K:
                    if O:
                        aq(g, u)
                    break
                K -= 1
                aY, = O
                u += aY - a
                a = aY & x
'''


co = '''
def cT(d, l, v, aX):
    n = len(d)
    P = v if aX == 1 else n - 1 - v
    ao = list(range(n))
    if aX == -1:
        ao.reverse()
    ao = ao[P:] + ao[:P]
    bn = list(range(n - P, n)) + list(range(n - P))
    if aX == -1:
        bn.reverse()
    c = [y] * n
    aE = c.copy()
    x = A
    p = 0
    for aa, f in enumerate(ao):
        o = p + f
        if o > aE[f]:
            return None
        c[f] = o
        bo = aa + 1
        if bo == n:
            break
        ay = y
        for e in d[f]:
            a = e & x
            ca = bn[a]
            if ca == bo:
                if e < ay:
                    ay = e
            elif ca > bo:
                u = p + e
                if u < aE[a]:
                    aE[a] = u
        if ay == y:
            return None
        p += ay - ao[bo]

    h = {v: c}
    an = False
    for b, w in l.items():
        if b == v:
            continue
        dd = bn[b]
        aK = {a for a in w if bn[a] < dd}
        bC = h[b] = [y] * n
        if aK:
            if not an:
                exec(aD, globals())
                V = [0] * n
                an = True
            aT(d, b, aK, bC, 0, V)
        bC[b] = b
        H = c[b] - b
        for a in w - aK:
            bC[a] = c[a] - H
    return h
'''


cf = '''
def de(d, l, v):
    K = set(l)
    K.remove(v)
    M = {v}
    ai = [v]
    av = 32
    for f in ai:
        for e in d[f]:
            if not av:
                return False
            av -= 1
            a = e & A
            if a not in M:
                M.add(a)
                K.discard(a)
                if not K:
                    return True
                ai.append(a)
    return False


def cI(d, l, cK):
    aG = max(64, len(d) // 4)
    if len(d) >= 4096 and 2 <= len(l) <= 8 and min(map(len, l.values()), default=128) >= 128:
        n = len(d)
        for v in l:
            Q = (v - 1) % n
            if (Q in l and len(d[v]) <= 32
                    and max([(v - b) % n for b in l]) < len(l)
                    and Q in [e & A for e in d[v]]):
                exec(co, globals())
                h = cT(d, l, v, -1)
                if h is not None:
                    return h
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for f in l:
            if min([e & A for e in d[f][:8]], default=f + 1) <= f:
                break
        else:
            if (len(l) > 1
                    and max(map(len, map(d.__getitem__, l))) >= aG
                    and min(map(len, l.values()), default=128) >= 128):
                exec(ci, globals())
                h = cP(d, l)
            else:
                exec(cj, globals())
                h = cO(d, l)
            if h is not None:
                return h
    an = False
    h = {}
    if 2 <= len(l) <= 8 and min(map(len, l.values()), default=128) >= 128:
        v = min(l)
        if de(d, l, v):
            exec(cr, globals())
            exec(aD, globals())
            V = [0] * len(d)
            return cB(d, l, v, h, V)

    bd = len(d) >= 4096 and len(l) >= 3 and max(map(len, map(d.__getitem__, l))) < 64
    for b, w in l.items():
        c = h[b] = [y] * len(d)
        J = d[b]
        if (w and len(l) == 1 and len(J) >= aG
                and [not d[e & A] for e in J].count(True) * 2 >= len(J)):
            exec(ck, globals())
            cX(d, b, w, c)
        elif (len(d) >= 4096 and len(J) < 64
              and (3 * len(w) >= len(d)
                   or bd and 5 * len(w) >= len(d))):
            if "bW" not in globals():
                exec(cb, globals())
            bW(d, b, c)
        else:
            if not an:
                exec(aD, globals())
                an = True
                V = [0] * len(d)
            aT(d, b, w, c, 0, V, not cK)
    return h
'''

cm = '''
def cz(d, r, L, k, aA):
    al = [-1] * len(r)
    l = {}
    for at, (b, a) in enumerate(zip(r, L)):
        if b == a:
            al[at] = 0
        else:
            l.setdefault(b, []).append((a, at))

    if k is None and len(d) >= 8192 and len(l) >= 64 and len(r) <= 4096:
        G = range(0, len(r), max(1, len(r) // 16))
        if sum(abs(r[i] - L[i]) > 256 for i in G) * 2 >= len(G):
            exec(ce, globals())
            cN(d, l)

    c = [y] * len(d)
    V = [0] * len(d) if k is None else None
    H = 0
    for b, w in l.items():
        C = {a for a, _ in w}
        # Labels from earlier searches lie above the current distance window.
        H -= y
        if k is None:
            aT(d, b, C, c, H, V)
        else:
            by(d, b, C, c, H, k)
        bb = H + y
        for a, at in w:
            I = c[a]
            if I < bb:
                al[at] = (I - H) >> aA
    return al
'''


ce = '''
def cN(d, l):
    x = A
    for f in range(0, len(d), max(1, len(d) // 32)):
        if any(abs((e & x) - f) > 256 for e in d[f]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    aB = []
    P = j = 0
    for f, O in enumerate(d):
        for e in O:
            a = e & x
            if a > j:
                j = a
            elif a < P:
                while aB and aB[-1] > a:
                    aB.pop()
                P = aB[-1] if aB else 0
        if f == j:
            P = j = f + 1
            aB.append(P)
    if len(aB) == 1:
        return
    aW = [0] * len(d)
    for at, N in enumerate(aB):
        P = aB[at - 1] if at else 0
        aW[P:N] = [at] * (N - P)
    for b, w in list(l.items()):
        ba = [(a, F) for a, F in w
                 if aW[a] == aW[b]]
        if ba:
            l[b] = ba
        else:
            del l[b]

'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
ch = '''
def cy(d, r, L, aw, k, ad):
    aA = R if k is None else 0
    if len(aw) == 1:
        b = next(iter(aw))
        w = set(L)
        w.discard(b)
        l = {b: w}
    else:
        l = {b: set() for b in aw}
        for b, a in zip(r, L):
            l[b].add(a)
        for b, w in l.items():
            w.discard(b)

    if k is not None:
        h = dh(d, l, k)
    elif ad == 1:
        exec(cl, globals())
        h = cw(d, l)
        aA = 0
    elif ad == 2 and min(map(len, l.values()), default=128) >= 128:
        exec(cg, globals())
        h = cJ(d, l)
    else:
        h = None
        if (len(d) >= 1024 and 2 <= len(l) <= 8
                and 8 <= sum(map(len, l.values())) <= 64):
            exec(ct, globals())
            h = df(d, l)
        if h is None:
            exec(cf, globals())
            h = cI(d, l, ad == 2)
    if len(h) == 1:
        c = next(iter(h.values()))
        return [-1 if (I := c[a]) == y else I >> aA
                for a in L]
    return [-1 if (I := h[b][a]) == y else I >> aA
            for b, a in zip(r, L)]
'''


cq = '''
def cU(ac, W, q, bq):
    r = None
    if W is None and q >= 8192:
        G = ac[:64:2]
        B = G[0]
        bx = len(set(G))
        if bx <= 4 and (not bq or bx == 1):
            bh = ac[::2]
            if bx == 1 and B == bh[-1] and bh.count(B) == q:
                r = [int(B)] * q
            elif not bq:
                cS = {aI: int(aI) for aI in set(G)}
                try:
                    r = list(map(cS.__getitem__, bh))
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


def cA(d, r, L, aw, k, ad):
    if len(aw) <= 8:
        exec(ch, globals())
        return cy(d, r, L, aw, k, ad)
    aA = R if k is None else 0
    if k is None:
        exec(aD, globals())
    exec(cm, globals())
    return cz(d, r, L, k, aA)


def da(d, q, r, L, k, ad):
    aw = set(r)
    if k is None and q >= 1024 and len(aw) * 4 >= len(d):
        exec(cd, globals())
        ag = bs(d)
        if ag is not None:
            return cx(ag, r, L)
    return cA(d, r, L, aw, k, ad)
'''


def bF(Y, aQ):
    with open(Y, "wb") as X:
        X.write(aQ)


cs = '''
def db(n, m, E):
    z = E.split()
    d = [[] for _ in range(n)]
    S = map(int, z[:3 * m])
    for b, a, k in zip(S, S, S):
        d[b].append((k << R) | a)
    ah = list(map(int, z[3 * m:]))
    return cC(d, ah[::2], ah[1::2])


def cC(d, r, L):
    h = {}
    x = A
    ab = R
    T = y
    av = 4096
    for b in set(r):
        c = h[b] = [T] * len(d)
        c[b] = b
        aV = [b]
        for o in aV:
            f = o & x
            if o != c[f]:
                continue
            J = d[f]
            av -= len(J) + 1
            if av < 0:
                return None
            p = o - f
            for e in J:
                a = e & x
                u = p + e
                if u < c[a]:
                    c[a] = u
                    aV.append(u)
    return [-1 if (I := h[b][a]) == T else I >> ab
            for b, a in zip(r, L)]
'''


cp = '''
def dg(E, q):
    W = E.rsplit(bytes((10,)), q + 1)
    E = W.pop(0)
    W.pop()
    aU = dict.fromkeys(W)
    return W, aU, E, b" ".join(aU).split()


def cW(X, W, aU):
    cV = dict(zip(aU, X))
    return map(cV.__getitem__, W)
'''


cu = '''
def cG(n, m, E, ac):
    d = [[] for _ in range(n)]
    bM = 3 * m
    bL = 3 * (m // 16)
    bU = 3 * max(1, m // 24)
    bV = 3 * n <= m <= 5 * n
    bu = 0
    bz = True
    bw = 1 << R
    bN = bytes((10,))
    H = P = 0
    bA = len(E)
    bp = None
    while H < bM:
        j = P + 16384
        if j < bA:
            j = E.rfind(bN, P, j) + 1
            if j <= P:
                j = E.find(bN, P) + 1 or bA
        ar = E[P:j].split()
        if bp:
            ar[:0] = bp
            bp = None
        K = bM - H
        aN = len(ar)
        if aN >= K:
            if ac is None:
                ac = ar[K:]
                if j < bA:
                    ac.extend(E[j:].split())
            del ar[K:]
            aN = K
        elif cM := aN % 3:
            aN -= cM
            bp = ar[aN:]
            del ar[aN:]
        if bu <= 1:
            G = ar[(2 - H) % bL::bL]
            bu += len(G) - G.count(b"0") - G.count(b"1") - G.count(b"2")
        if bV and bz:
            G = ar[(2 - H) % bU::bU]
            bz = max(map(len, G), default=0) <= 5
        S = map(int, ar)
        for b, a, k in zip(S, S, S):
            d[b].append(k * bw + a)
        del S, ar
        H += aN
        P = j
    ad = 1 if bu <= 1 else 2 if bV and bz else 0
    return d, ac, ad

'''


def D():
    global R, A, y, heapify, heappop, heappush
    if len(sys.argv) > 1:
        bJ, bm = sys.argv[1:]
    else:
        bv, = posix.listdir("/input")
        bJ = "/input/" + bv
        bm = "/output/" + bv[:-3] + ".out"

    with open(bJ, "rb") as bI:
        n, m, q = map(int, bI.readline().split())
        E = bI.read()
    if not m:
        aC = iter(E.split())
        aQ = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(aC, aC)])
        bF(bm, aQ)
        posix._exit(0)

    import gc

    gc.disable()
    R = (n - 1).bit_length()
    A = (1 << R) - 1
    y = 10**18 << R

    if n <= 128 and m <= 256 and q <= 128:
        exec(cs, globals())
        al = db(n, m, E)
        if al is not None:
            bF(bm, "\n".join(map(str, al)).encode())
            posix._exit(0)

    W = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and E.endswith(b"\n") and (
            (am := len(set(E[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(E[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and am <= 62
            and len(set(E[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        exec(cp, globals())
        W, aU, E, ac = dg(E, q)

    if W is None:
        ac = None

    # Batch setup pays off on larger edge lists. A wide-weight workload
    # with many different query sources can favor the bulk split.
    if (m >= 16384 and (ae := E[:512].split()[2:-1:3])
            and ae.count(ae[0]) != len(ae)
            and (W is not None or q < m // 2 or max(map(len, ae)) <= 9
                 or len(set(E[-512:].rsplit(None, 64)[1::2])) <= 8)):
        exec(cu, globals())
        from _heapq import heapify, heappop, heappush
        d, ac, ad = cG(n, m, E, ac)
        k = None
        del E
    else:
        ax = 3 * m
        if W is None:
            z = E.split(None, ax)
            ac = z.pop().split()
        else:
            z = E.split()
        del E
        exec(cc, globals())
        d, k, ad = cE(n, m, z, ax)
    exec(cq, globals())
    bq = k is not None and k >= 1 << 30
    r, L = cU(ac, W, q, bq)
    al = da(d, q, r, L, k, ad)
    if W is None and len(al) >= 8192:
        aQ = (b"%d" + b"\n%d" * (len(al) - 1)) % tuple(al)
    else:
        X = map(str, al)
        if W is not None:
            X = cW(X, W, aU)
        aQ = "\n".join(X).encode()
    bF(bm, aQ)
    posix._exit(0)


if __name__ == "__main__":
    D()

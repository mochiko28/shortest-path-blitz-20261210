import posix
import sys

bM = '''
def ch(I, b):
    af = {}
    for e in I:
        a = e & A
        if a != b and e < af.get(a, y):
            af[a] = e
    return af.values()


def bE(I, b, E, c, az):
    r = A
    if not E and len(I) >= az:
        # A fresh distance array can record the best seed for each target.
        V = y
        ci = []
        for o in I:
            a = o & r
            ca = c[a]
            if o < ca:
                if ca is V:
                    ci.append(a)
                c[a] = o
        f = [c[a] for a in ci]
    else:
        f = [E + e for e in ch(I, b)]
        for o in f:
            c[o & r] = o
    heapify(f)
    return f
'''


cm = '''
def cP(n, U, al, bv):
    d = [[] for _ in range(n)]
    if al:
        for b, a in zip(U, U):
            d[b].append(a)
    elif bv:
        bA = 1 << X
        for b, a, l in zip(U, U, U):
            d[b].append(l * bA + a)
    else:
        for b, a, l in zip(U, U, U):
            d[b].append((l << X) | a)
    return d


def cO(n, m, z, aC):
    global heapify, heappop, heappush
    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    bk = z[2]
    l = None
    if bk == z[3 * (m // 2) + 2] == z[aC - 1]:
        ae = z[2:aC:3]
        if ae.count(bk) == m:
            l = int(bk)
        del ae
    if l is not None:
        exec(cF, globals())
    else:
        from _heapq import heapify, heappop, heappush
    am = False
    if l is None and m >= 1024:
        J = z[2:aC:3 * (m // 16)]
        am = len(J) - J.count(b"0") - J.count(b"1") - J.count(b"2") <= 1
    ad = int(am)
    if (l is None and not am and 3 * n <= m <= 5 * n
            and max(map(len, z[2:aC:3 * max(1, m // 24)])) <= 5):
        ad = 2
    bv = len(bk) <= 9 and len(z[aC - 1]) <= 9
    if l is not None:
        del z[2:aC:3]
    d = cP(n, map(int, z), l is not None, bv)
    return d, l, ad
'''


cn = '''
def bu(d):
    V = y
    r = A
    ai = [V] * len(d)
    for b, I in enumerate(d):
        aw = -1
        af = V
        for e in I:
            a = e & r
            if a == b:
                continue
            if a != aw:
                if aw != -1:
                    return None
                aw = a
            if e < af:
                af = e
        ai[b] = af

    # Each exit must end at a sink or lead straight back to the source.
    for b, e in enumerate(ai):
        if e != V:
            aV = ai[e & r]
            if aV != V and (aV & r) != b:
                return None
    return ai


def cH(ai, u, O):
    V = y
    r = A
    T = X
    return [0 if b == a else
            e >> T if (e := ai[b]) != V and e & r == a else -1
            for b, a in zip(u, O)]

'''


cF = '''
def bD(d, b, C, c, E, l):
    c[b] = E
    if not C or not d[b]:
        return

    be = E + y
    if l == 0:
        bJ = [b]
        while bJ:
            g = bJ.pop()
            C.discard(g)
            if not C:
                break
            for a in d[g]:
                if c[a] >= be:
                    c[a] = E
                    bJ.append(a)
    else:
        if not E and l >= 1 << 30 and len(d) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            bi = [b]
            bQ = 0
            bP = 127
            for av, g in enumerate(bi):
                bn = c[g] + l
                for a in d[g]:
                    if c[a] >= be:
                        c[a] = bn
                        bi.append(a)
                if av == bP:
                    C.difference_update(bi[bQ:])
                    if not C:
                        return
                    bQ = len(bi)
                    bP += 128
            return
        aL = [b]
        bn = E + l
        while aL and C:
            bX = []
            for g in aL:
                C.discard(g)
                if not C:
                    break
                for a in d[g]:
                    if c[a] >= be:
                        c[a] = bn
                        bX.append(a)
            aL = bX
            bn += l


def dq(d, k, l):
    h = {}
    n = len(d)
    if l >= 1 << 30 and n >= 4096 and len(k) > 1:
        for b, w in k.items():
            G = d[b]
            if w and len(G) == 1 and G[0] != b and G[0] in k:
                R = G[0]
                # Every path from source to another vertex starts at successor.
                C = k[R] | (w - {b})
                C.discard(R)
                cj = h[R] = [y] * n
                bD(d, R, C, cj, 0, l)
                c = h[b] = [y] * n
                for a in w:
                    L = cj[a]
                    if L != y:
                        c[a] = l + L
                c[b] = 0
                break
    for b, w in k.items():
        if b not in h:
            c = h[b] = [y] * n
            bD(d, b, w, c, 0, l)
    return h
'''


aA = '''
bE = None


def aN(d, b, C, c, E, S, di=True):
    r = A
    B = E + b
    c[b] = B
    if not C or not d[b]:
        return

    bK = b + 1
    K = len(C)
    for a in C:
        S[a] = bK

    I = d[b]
    if len(I) >= 64:
        if bE is None:
            exec(bM, globals())
        f = bE(I, b, E, c, max(64, len(d) // 4))
    else:
        f = [B]

    while f:
        o = heappop(f)
        g = o & r
        if o != c[g]:
            continue
        if S[g] == bK:
            K -= 1
            if not K:
                break
        v = o - g
        for e in d[g]:
            a = e & r
            p = v + e
            if p < c[a]:
                c[a] = p
                if di:
                    aV = d[a]
                    if len(aV) <= 1 and S[a] != bK:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not aV:
                            continue
                        bb, = aV
                        p += bb - a
                        a = bb & r
                        if p >= c[a]:
                            continue
                        c[a] = p
                heappush(f, p)
'''


cu = '''
def dg(d, b, C, c):
    bm = {a for a in C if not d[a]}
    C.difference_update(bm)
    c[b] = b
    f = []
    r = A
    I = d[b]
    if len(I) >= len(d) // 2:
        V = y
        for o in I:
            a = o & r
            if o < c[a]:
                c[a] = o
        for a, G in enumerate(d):
            if not G or a == b or c[a] == V:
                continue
            # A return to the source cannot improve any label.
            for e in G:
                if (e & r) != b:
                    f.append(c[a])
                    break
    else:
        exec(bM, globals())
        for o in ch(I, b):
            a = o & r
            c[a] = o
            if d[a]:
                f.append(o)
    heapify(f)

    bl = None
    while f:
        if not C and bl is None:
            bl = max((c[a] >> X for a in bm), default=0)
        o = heappop(f)
        if bl is not None and o >> X >= bl:
            break
        g = o & A
        if o != c[g]:
            continue
        C.discard(g)
        if not C and not bm:
            break
        v = o ^ g
        for e in d[g]:
            a = e & A
            p = v + e
            if p < c[a]:
                c[a] = p
                if d[a]:
                    heappush(f, p)
'''




cx = '''
def bt(d):
    # A nondecreasing prefix is a shortest-path potential if every arc
    # respects it and every consecutive step has a tight edge.
    c = [y] * len(d)
    aI = c.copy()
    r = A
    v = 0
    for g, I in enumerate(d):
        o = v + g
        if o > aI[g]:
            return None
        c[g] = o
        aD = y
        R = g + 1
        for e in I:
            a = e & r
            if a == R:
                if e < aD:
                    aD = e
            elif a > R:
                p = v + e
                if p < aI[a]:
                    aI[a] = p
        if aD == y and R < len(d):
            return None
        v += aD - R
    return c


'''


cB = '''
def dh(d, x, dl):
    c = [y] * len(d)
    aQ = [0] * len(d)
    c[x] = x
    f = [x]
    while f:
        o = heappop(f)
        g = o & A
        if o != c[g]:
            continue
        v = o ^ g
        r = aQ[g] | dl.get(g, 0)
        aQ[g] = r
        for e in d[g]:
            a = e & A
            p = v + e
            if p < c[a]:
                c[a] = p
                aQ[a] = r
                heappush(f, p)
    return c, aQ


def cL(d, k, x, h, S):
    T = {b: 1 << i for i, b in enumerate(k) if b != x}
    aH = None
    if x == 0 and len(d[0]) < 16 and any(e & A == 1 for e in d[0]):
        exec(cx, globals())
        aH = bt(d)
    if aH is None:
        aE, aQ = dh(d, x, T)
    else:
        aE = aH
    h[x] = aE
    del k[x]
    for b, w in k.items():
        c = [y] * len(d)
        N = T[b]
        if aH is None:
            bh = {a for a in w if aQ[a] & N}
        else:
            bh = {a for a in w if a >= b}
        aN(d, b, w - bh, c, 0, S)
        # A suffix of a shortest path is itself shortest.
        E = aE[b] & ~A
        for a in bh:
            c[a] = aE[a] - E
        h[b] = c
    return h
'''


ct = '''
def cY(d, k):
    r = A
    V = y
    # Increasing edges let us settle labels in vertex order.
    for b in range(len(d) - 1, -1, -1):
        for e in d[b]:
            if (e & r) <= b:
                return None

    h = {}
    for b, w in k.items():
        c = h[b] = [V] * len(d)
        c[b] = b
        M = max(w, default=b)
        if M <= b or not d[b]:
            continue
        B = M
        for e in d[b]:
            a = e & r
            if e < c[a]:
                c[a] = e
                if a < B:
                    B = a
        for g in range(B, M):
            o = c[g]
            if o != V:
                v = o - g
                for e in d[g]:
                    a = e & r
                    p = v + e
                    if p < c[a]:
                        c[a] = p
    return h
'''


cs = '''
def cZ(d, k):
    r = A
    V = y
    M = 1 + max(max(w, default=b) for b, w in k.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for g in range(M, len(d)):
        for e in d[g]:
            if e & r < M:
                return None
    h = {}
    for b, w in k.items():
        c = h[b] = [V] * len(d)
        c[b] = b
        if b >= M or not w:
            continue
        B = M
        for e in d[b]:
            a = e & r
            if a <= b:
                return None
            if e < c[a]:
                c[a] = e
                if a < B:
                    B = a
        for g in range(B, M):
            o = c[g]
            if o != V:
                v = o - g
                for e in d[g]:
                    a = e & r
                    if a <= g:
                        return None
                    p = v + e
                    if p < c[a]:
                        c[a] = p
    return h

'''


cv = '''
def cG(d, k):
    h = {}
    T = X
    r = A
    x = at = None
    for b in k:
        if len(d[b]) > 32:
            continue
        for e in d[b]:
            a = e & r
            if (a != b and e >> T <= 1 and a in k
                    and len(d[a]) <= 32 and b in d[a]):
                x, at = b, a
                break
        if at is not None:
            break
    if at is not None:
        k = {x: k[x], **k}
    for b, w in k.items():
        if b in h:
            continue
        c = h[b] = [y] * len(d)
        c[b] = 0
        K = len(w)
        if not K:
            continue
        S = [False] * len(d)
        for a in w:
            S[a] = True
        aG = ([b], [], [])
        aT = []
        v = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while K:
            aJ, bH, bc = aG
            cU = (aJ.append, bH.append, bc.append)
            while aT and aT[0] >> T <= v:
                aJ.append(heappop(aT) & r)
            for g in aJ:
                if c[g] != v:
                    continue
                if S[g]:
                    K -= 1
                    if not K:
                        break
                for e in d[g]:
                    a = e & r
                    l = e >> T
                    p = v + l
                    if p < c[a]:
                        c[a] = p
                        try:
                            cU[l](a)
                        except IndexError:
                            heappush(aT, (p << T) | a)
            aJ.clear()
            if bH or bc:
                aG = (bH, bc, aJ)
                v += 1
            elif aT:
                v = aT[0] >> T
            else:
                break
        # Reuse only after the ordinary root search has exhausted its frontier.
        if b == x and K:
            aE = h[x]
            if not aE[at]:
                h[at] = aE
            else:
                # The direct arcs give d(root, partner) = 1 and d(partner, root) = 0.
                # A partner path improves on the root label iff every edge is tight.
                c = h[at] = aE.copy()
                c[at] = 0
                cb = [at]
                for g in cb:
                    v = aE[g]
                    for e in d[g]:
                        a = e & r
                        p = v + (e >> T)
                        # A root relaxation cannot beat the certified root
                        # label, so it cannot revisit an already lowered one.
                        if p == c[a]:
                            c[a] = p - 1
                            cb.append(a)
    return h
'''


cD = '''
def cN(d, an, b, a, aP=None):
    aU = 1024 if aP is None else min(1024, aP[0])
    if aU <= 1:
        return None
    T = X
    r = A
    W = heappop
    aj = heappush
    bw = [y] * len(d)
    bB = [y] * len(d)
    bw[b] = b
    bB[a] = a
    ag = [b]
    bg = [a]
    af = y
    ah = aU
    while ag and bg:
        # A sum of packed keys can only overestimate the distance sum.
        bU, cc = ag[0], bg[0]
        if bU + cc >= af and (bU >> T) + (cc >> T) >= af >> T:
            break
        if len(ag) <= len(bg):
            f, c, bz, ce = ag, bw, bB, d
        else:
            f, c, bz, ce = bg, bB, bw, an
        o = W(f)
        g = o & r
        if o is not c[g]:
            continue
        ah -= 1
        if not ah:
            return None
        v = o - g
        for e in ce[g]:
            aw = e & r
            p = v + e
            if p < c[aw]:
                c[aw] = p
                aj(f, p)
                bZ = bz[aw]
                if bZ != y:
                    bT = p + bZ - 2 * aw
                    if bT < af:
                        af = bT
    if aP is not None:
        aP[0] -= aU - ah
    return af


def do(d, k):
    # Nearby targets often settle before building a reverse graph would pay off.
    bY = 0
    for b, w in k.items():
        da = {e & A for e in d[b]}
        bY += len(w - da)
    if bY < 8:
        return None

    r = A
    an = [[] for _ in d]
    for b, G in enumerate(d):
        for e in G:
            a = e & r
            an[a].append(e - a + b)

    # Reverse exploration is outside the forward reach bound. Cap total
    # settlements per source using the largest row on either side.
    dr = max(max(map(len, d)), max(map(len, an)))
    ah = 65536 // (1 + dr)
    if ah <= 1:
        return None
    h = {}
    S = [0] * len(d)
    aq = False
    for b, w in k.items():
        c = h[b] = [y] * len(d)
        c[b] = b
        aP = [ah]
        for a in w:
            L = cN(d, an, b, a, aP)
            if L is None:
                if not aq:
                    exec(aA, globals())
                    aq = True
                c = h[b] = [y] * len(d)
                aN(d, b, w, c, 0, S)
                break
            if L != y:
                c[a] = L + a
    return h
'''


cq = '''
from _signal import ITIMER_VIRTUAL, SIGVTALRM, SIG_IGN, setitimer, signal


class BlockSearchExpired(Exception):
    pass


aR = False


def cV(dt, ds):
    if aR:
        raise BlockSearchExpired


def cS(d, k):
    global aR
    if aR:
        return bN(d, k)
    signal(SIGVTALRM, cV)
    try:
        try:
            aR = True
            setitimer(ITIMER_VIRTUAL, 0.080)
            return bN(d, k)
        finally:
            aR = False
            setitimer(ITIMER_VIRTUAL, 0)
            # Disarming stops the timer. Ignoring its signal clears any
            # pending delivery for this dedicated process.
            signal(SIGVTALRM, SIG_IGN)
    except BlockSearchExpired:
        # An expiry at the start of cleanup can interrupt the disarm.
        aR = False
        setitimer(ITIMER_VIRTUAL, 0)
        signal(SIGVTALRM, SIG_IGN)
    exec(aA, globals())
    h = {}
    S = [0] * len(d)
    for b, w in k.items():
        c = h[b] = [y] * len(d)
        aN(d, b, w, c, 0, S)
    return h


def bN(d, k):
    h = {}
    # Drain every improvement in a 128-distance block before advancing.
    ax = X + 7
    r = A
    bO = 1 << (X + 17)
    aq = False
    for b, w in k.items():
        c = h[b] = [bO] * len(d)
        c[b] = b
        if not w:
            continue
        aG = [[] for _ in range(1024)]
        aG[0].append(b)
        if 8 * len(w) >= len(d):
            # A broad batch benefits from draining the bounded frontier
            # without target bookkeeping on each settled label.
            for G in aG:
                for o in G:
                    g = o & r
                    if o is not c[g]:
                        continue
                    v = o - g
                    for e in d[g]:
                        a = e & r
                        p = v + e
                        if p < c[a]:
                            c[a] = p
                            aG[p >> ax].append(p)
            K = max(map(c.__getitem__, w)) == bO
        else:
            C = [False] * len(d)
            for a in w:
                C[a] = True
            K = len(w)
            for G in aG:
                for o in G:
                    g = o & r
                    if o is not c[g]:
                        continue
                    if C[g]:
                        C[g] = False
                        K -= 1
                    v = o - g
                    for e in d[g]:
                        a = e & r
                        p = v + e
                        if p < c[a]:
                            c[a] = p
                            aG[p >> ax].append(p)
                if not K:
                    break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if K:
            if not aq:
                exec(aA, globals())
                aq = True
            c = h[b] = [y] * len(d)
            aN(d, b, w, c, 0, [0] * len(d))
    return h
'''


cl = '''
def cg(d, b, c):
    r = A
    W = heappop
    aj = heappush
    c[b] = b
    f = [b]
    # Bound speculative forwarding across the whole search. Once the budget
    # is spent, later improvements go through the heap in distance order.
    K = len(d)
    while f:
        o = W(f)
        g = o & r
        if o is not c[g]:
            continue
        I = d[g]
        v = o - g
        for e in I:
            a = e & r
            p = v + e
            while p < c[a]:
                c[a] = p
                G = d[a]
                if len(G) != 1 or not K:
                    if G:
                        aj(f, p)
                    break
                K -= 1
                bb, = G
                p += bb - a
                a = bb & r
'''


cy = '''
def dc(d, k, x, ba):
    n = len(d)
    Q = x if ba == 1 else n - 1 - x
    ar = list(range(n))
    if ba == -1:
        ar.reverse()
    ar = ar[Q:] + ar[:Q]
    bp = list(range(n - Q, n)) + list(range(n - Q))
    if ba == -1:
        bp.reverse()
    c = [y] * n
    aI = c.copy()
    r = A
    v = 0
    for aa, g in enumerate(ar):
        o = v + g
        if o > aI[g]:
            return None
        c[g] = o
        bq = aa + 1
        if bq == n:
            break
        aD = y
        for e in d[g]:
            a = e & r
            ck = bp[a]
            if ck == bq:
                if e < aD:
                    aD = e
            elif ck > bq:
                p = v + e
                if p < aI[a]:
                    aI[a] = p
        if aD == y:
            return None
        v += aD - ar[bq]

    h = {x: c}
    aq = False
    for b, w in k.items():
        if b == x:
            continue
        dm = bp[b]
        aM = {a for a in w if bp[a] < dm}
        bI = h[b] = [y] * n
        if aM:
            if not aq:
                exec(aA, globals())
                S = [0] * n
                aq = True
            aN(d, b, aM, bI, 0, S)
        bI[b] = b
        E = c[b] - b
        for a in w - aM:
            bI[a] = c[a] - E
    return h
'''


cp = '''
def dn(d, k, x):
    K = set(k)
    K.remove(x)
    P = {x}
    bf = [x]
    ah = 32
    for g in bf:
        for e in d[g]:
            if not ah:
                return False
            ah -= 1
            a = e & A
            if a not in P:
                P.add(a)
                K.discard(a)
                if not K:
                    return True
                bf.append(a)
    return False


def cR(d, k, cT):
    az = max(64, len(d) // 4)
    if len(d) >= 4096 and 2 <= len(k) <= 8 and min(map(len, k.values()), default=128) >= 128:
        n = len(d)
        for x in k:
            R = (x - 1) % n
            if (R in k and len(d[x]) <= 32
                    and max([(x - b) % n for b in k]) < len(k)
                    and R in [e & A for e in d[x]]):
                exec(cy, globals())
                h = dc(d, k, x, -1)
                if h is not None:
                    return h
    # The highest-numbered vertex can only have non-increasing edges.
    if len(d) >= 256 and not d[-1]:
        for g in k:
            if min([e & A for e in d[g][:8]], default=g + 1) <= g:
                break
        else:
            if (len(k) > 1
                    and max(map(len, map(d.__getitem__, k))) >= az
                    and min(map(len, k.values()), default=128) >= 128):
                exec(cs, globals())
                h = cZ(d, k)
            else:
                exec(ct, globals())
                h = cY(d, k)
            if h is not None:
                return h
    aq = False
    h = {}
    if 2 <= len(k) <= 8 and min(map(len, k.values()), default=128) >= 128:
        x = min(k)
        if dn(d, k, x):
            exec(cB, globals())
            exec(aA, globals())
            S = [0] * len(d)
            return cL(d, k, x, h, S)

    aY = len(d) >= 4096 and len(k) >= 3 and max(map(len, map(d.__getitem__, k))) < 64
    for b, w in k.items():
        c = h[b] = [y] * len(d)
        I = d[b]
        if (w and len(k) == 1 and len(I) >= az
                and [not d[e & A] for e in I].count(True) * 2 >= len(I)):
            exec(cu, globals())
            dg(d, b, w, c)
        elif (len(d) >= 4096 and len(I) < 64
              and (3 * len(w) >= len(d)
                   or aY and 5 * len(w) >= len(d))):
            if "cg" not in globals():
                exec(cl, globals())
            cg(d, b, c)
        else:
            if not aq:
                exec(aA, globals())
                aq = True
                S = [0] * len(d)
            aN(d, b, w, c, 0, S, not cT)
    return h
'''

cw = '''
def cJ(d, u, O, l, ax):
    ao = [-1] * len(u)
    k = {}
    for av, (b, a) in enumerate(zip(u, O)):
        if b == a:
            ao[av] = 0
        else:
            k.setdefault(b, []).append((a, av))

    if l is None and len(d) >= 8192 and len(k) >= 64 and len(u) <= 4096:
        J = range(0, len(u), max(1, len(u) // 16))
        if sum(abs(u[i] - O[i]) > 256 for i in J) * 2 >= len(J):
            exec(co, globals())
            cX(d, k)

    if l is None and k:
        exec(aA, globals())
    c = [y] * len(d)
    S = [0] * len(d) if l is None else None
    E = 0
    for b, w in k.items():
        C = {a for a, _ in w}
        # Labels from earlier searches lie above the current distance window.
        E -= y
        if l is None:
            aN(d, b, C, c, E, S)
        else:
            bD(d, b, C, c, E, l)
        be = E + y
        for a, av in w:
            L = c[a]
            if L < be:
                ao[av] = (L - E) >> ax
    return ao
'''


co = '''
def cX(d, k):
    r = A
    for g in range(0, len(d), max(1, len(d) // 32)):
        if any(abs((e & r) - g) > 256 for e in d[g]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    ay = []
    Q = j = 0
    for g, G in enumerate(d):
        for e in G:
            a = e & r
            if a > j:
                j = a
            elif a < Q:
                while ay and ay[-1] > a:
                    ay.pop()
                Q = ay[-1] if ay else 0
        if g == j:
            Q = j = g + 1
            ay.append(Q)
    if len(ay) == 1:
        return
    aZ = [0] * len(d)
    for av, M in enumerate(ay):
        Q = ay[av - 1] if av else 0
        aZ[Q:M] = [av] * (M - Q)
    for b, w in list(k.items()):
        bd = [(a, H) for a, H in w
                 if aZ[a] == aZ[b]]
        if bd:
            k[b] = bd
        else:
            del k[b]

'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
cr = '''
def cI(d, u, O, aB, l, ad):
    ax = X if l is None else 0
    if len(aB) == 1:
        b = next(iter(aB))
        w = set(O)
        w.discard(b)
        k = {b: w}
    else:
        k = {b: set() for b in aB}
        for b, a in zip(u, O):
            k[b].add(a)
        for b, w in k.items():
            w.discard(b)

    if l is not None:
        h = dq(d, k, l)
    elif ad == 1:
        exec(cv, globals())
        h = cG(d, k)
        ax = 0
    elif ad == 2 and min(map(len, k.values()), default=128) >= 128:
        exec(cq, globals())
        h = cS(d, k)
    else:
        h = None
        if (len(d) >= 1024 and 2 <= len(k) <= 8
                and 8 <= sum(map(len, k.values())) <= 64):
            exec(cD, globals())
            h = do(d, k)
        if h is None:
            exec(cp, globals())
            h = cR(d, k, ad == 2)
    if len(h) == 1:
        c = next(iter(h.values()))
        return [-1 if (L := c[a]) == y else L >> ax
                for a in O]
    return [-1 if (L := h[b][a]) == y else L >> ax
            for b, a in zip(u, O)]
'''


cA = '''
def dd(ac, Y, q, bs):
    u = None
    if Y is None and q >= 8192:
        J = ac[:64:2]
        B = J[0]
        bC = len(set(J))
        if bC <= 4 and (not bs or bC == 1):
            bj = ac[::2]
            if bC == 1 and B == bj[-1] and bj.count(B) == q:
                u = [int(B)] * q
            elif not bs:
                db = {aK: int(aK) for aK in set(J)}
                try:
                    u = list(map(db.__getitem__, bj))
                except KeyError:
                    # A source absent from the sample can appear later.
                    pass
            if u is not None:
                O = list(map(int, ac[1::2]))
            del bj
    if u is None:
        ak = list(map(int, ac))
        u = ak[::2]
        O = ak[1::2]
    return u, O


def cK(d, u, O, aB, l, ad):
    if len(aB) <= 8:
        exec(cr, globals())
        return cI(d, u, O, aB, l, ad)
    ax = X if l is None else 0
    exec(cw, globals())
    return cJ(d, u, O, l, ax)


def dj(d, q, u, O, l, ad):
    aB = set(u)
    if l is None and q >= 1024 and len(aB) * 4 >= len(d):
        exec(cn, globals())
        ai = bu(d)
        if ai is not None:
            return cH(ai, u, O)
    return cK(d, u, O, aB, l, ad)
'''


def bL(ab, aS):
    with open(ab, "wb") as Z:
        Z.write(aS)


cC = '''
def dk(n, m, F):
    z = F.split()
    d = [[] for _ in range(n)]
    U = map(int, z[:3 * m])
    for b, a, l in zip(U, U, U):
        d[b].append((l << X) | a)
    ak = list(map(int, z[3 * m:]))
    return cM(d, ak[::2], ak[1::2])


def cM(d, u, O):
    h = {}
    r = A
    T = X
    V = y
    ah = 4096
    for b in set(u):
        c = h[b] = [V] * len(d)
        c[b] = b
        aX = [b]
        for o in aX:
            g = o & r
            if o != c[g]:
                continue
            I = d[g]
            ah -= len(I) + 1
            if ah < 0:
                return None
            v = o - g
            for e in I:
                a = e & r
                p = v + e
                if p < c[a]:
                    c[a] = p
                    aX.append(p)
    return [-1 if (L := h[b][a]) == V else L >> T
            for b, a in zip(u, O)]
'''


cz = '''
def dp(F, q):
    Y = F.rsplit(bytes((10,)), q + 1)
    F = Y.pop(0)
    Y.pop()
    aW = dict.fromkeys(Y)
    return Y, aW, F, b" ".join(aW).split()


def df(Z, Y, aW):
    de = dict(zip(aW, Z))
    return map(de.__getitem__, Y)
'''


cE = '''
def cQ(n, m, F, ac):
    d = [[] for _ in range(n)]
    aU = 3 * m
    bV = 3 * (m // 16)
    cd = 3 * max(1, m // 24)
    cf = 3 * n <= m <= 5 * n
    bx = 0
    bF = True
    bA = 1 << X
    bW = bytes((10,))
    E = Q = 0
    bG = len(F)
    br = None
    while E < aU:
        j = Q + 16384
        if j < bG:
            j = F.rfind(bW, Q, j) + 1
            if j <= Q:
                j = F.find(bW, Q) + 1 or bG
        au = F[Q:j].split()
        if br:
            au[:0] = br
            br = None
        K = aU - E
        aO = len(au)
        if aO >= K:
            if ac is None:
                ac = au[K:]
                if j < bG:
                    ac.extend(F[j:].split())
            del au[K:]
            aO = K
        elif cW := aO % 3:
            aO -= cW
            br = au[aO:]
            del au[aO:]
        if bx <= 1:
            J = au[(2 - E) % bV::bV]
            bx += len(J) - J.count(b"0") - J.count(b"1") - J.count(b"2")
        if cf and bF:
            J = au[(2 - E) % cd::cd]
            bF = max(map(len, J), default=0) <= 5
        U = map(int, au)
        for b, a, l in zip(U, U, U):
            d[b].append(l * bA + a)
        del U, au
        E += aO
        Q = j
    ad = 1 if bx <= 1 else 2 if cf and bF else 0
    return d, ac, ad

'''


def D():
    global X, A, y, heapify, heappop, heappush
    if len(sys.argv) > 1:
        bS, bo = sys.argv[1:]
    else:
        by, = posix.listdir("/input")
        bS = "/input/" + by
        bo = "/output/" + by[:-3] + ".out"

    with open(bS, "rb") as bR:
        n, m, q = map(int, bR.readline().split())
        F = bR.read()
    if not m:
        aF = iter(F.split())
        aS = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(aF, aF)])
        bL(bo, aS)
        posix._exit(0)

    import gc

    gc.disable()
    X = (n - 1).bit_length()
    A = (1 << X) - 1
    y = 10**18 << X

    if n <= 128 and m <= 256 and q <= 128:
        exec(cC, globals())
        ao = dk(n, m, F)
        if ao is not None:
            bL(bo, "\n".join(map(str, ao)).encode())
            posix._exit(0)

    Y = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and F.endswith(b"\n") and (
            (ap := len(set(F[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(F[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and ap <= 62
            and len(set(F[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        exec(cz, globals())
        Y, aW, F, ac = dp(F, q)

    if Y is None:
        ac = None

    # Batch setup pays off on larger edge lists. A wide-weight workload
    # with many different query sources can favor the bulk split.
    if (m >= 16384 and (ae := F[:512].split()[2:-1:3])
            and ae.count(ae[0]) != len(ae)
            and (Y is not None or q < m // 2 or max(map(len, ae)) <= 9
                 or len(set(F[-512:].rsplit(None, 64)[1::2])) <= 8)):
        exec(cE, globals())
        from _heapq import heapify, heappop, heappush
        d, ac, ad = cQ(n, m, F, ac)
        l = None
        del F
    else:
        aC = 3 * m
        if Y is None:
            z = F.split(None, aC)
            ac = z.pop().split()
        else:
            z = F.split()
        del F
        exec(cm, globals())
        d, l, ad = cO(n, m, z, aC)
    exec(cA, globals())
    bs = l is not None and l >= 1 << 30
    u, O = dd(ac, Y, q, bs)
    ao = dj(d, q, u, O, l, ad)
    if Y is None and len(ao) >= 8192:
        aS = (b"%d" + b"\n%d" * (len(ao) - 1)) % tuple(ao)
    else:
        Z = map(str, ao)
        if Y is not None:
            Z = df(Z, Y, aW)
        aS = "\n".join(Z).encode()
    bL(bo, aS)
    posix._exit(0)


if __name__ == "__main__":
    D()

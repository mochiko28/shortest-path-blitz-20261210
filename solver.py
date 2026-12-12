_base =   2097
def _load(a,b):exec(_parts[_base+a:_base+b],globals())
def dj(d, q, u, O, l, a):
  b = set(u)
  if l is None and q >= 1024 and len(b) * 4 >= len(d):
    _load( 2450, 3008)
    c = bu(d)
    if c is not None:
      return cH(c, u, O)
  if len(b) <= 8:
    if l is None:
      _load(19027,19683)
    else:
      _load(19980,20314)
    return cI(d, u, O, b, l, a)
  e = X if l is None else 0
  _load(17937,18729)
  return cJ(d, u, O, l, e)
def D():
  global X, A, y, heapify, heappop, heappush
  n,m,q,F,j,start=globals().pop("_job")
  X = (n - 1).bit_length()
  A = (1 << X) - 1
  y = 10**18 << X
  Y = b = None
  end = len(F)
  if q >= 8192 and F[-1:] == b"\n" and (
      (a := len(set(F[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
      or q >= 16384 and len(set(F[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
      or q <= 24000 and a <= 62
      and len(set(F[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
    _load(20314,22157)
    if (packed := dp(F, q, start, end)) is not None:
      Y, i, end, b = packed
    del packed
  e = F[start:start+512].split()[2:-1:3] if m >= 8192 else ()
  if (e
      and e.count(e[0]) != len(e)
      and (Y is not None or q < m // 2 or max(map(len, e)) <= 9
         or len(set(F[-512:].rsplit(None, 64)[1::2])) <= 8
         or len(set(samples := F[start:start+1024].split()[::3])) * 4 < 3 * len(samples))):
    _load(22157,24028)
    from _heapq import heapify, heappop, heappush
    d, b, c, parsed = cQ(n, m, F, b, start, end)
    l = None
    del F
  else:
    _load(  450, 2450)
    d, l, c, b = bulk(n, m, F, start, end, Y, b, e)
    del F
    parsed = None
  k = l is not None and l >= 1 << 30
  if parsed is not None:
    u, O = parsed
  elif Y is None:
    u, O = dd(b, q, k)
  else:
    numbers = list(map(int, b))
    u, O = numbers[::2], numbers[1::2]
    del numbers
  del parsed
  del b
  f = dj(d, q, u, O, l, c)
  if l == 0 and Y is None and len(f) >= 4096:
    h = zero_output(f)
  elif Y is None and f:
    h = (b"%d" + b"\n%d" * (len(f) - 1)) % tuple(f)
  elif Y is not None:
    return df(j, f, Y, i)
  else:
    h = b""
  W(j, h)

def ch(I, b):
  c = {}
  for e in I:
    a = e & A
    if a != b and e < c.get(a, y):
      c[a] = e
  return c.values()
def bE(I, b, E, c, h):
  r = A
  if not E and len(I) >= h:
    V = y
    g = []
    for o in I:
      a = o & r
      d = c[a]
      if o < d:
        if d is V:
          g.append(a)
        c[a] = o
    f = [c[a] for a in g]
  else:
    f = [E + e for e in ch(I, b)]
    for o in f:
      c[o & r] = o
  heapify(f)
  return f
def dd(a, q, d):
  if q >= 8192:
    J = set(a[:64:2])
    c = len(J)
    if c <= 4 and (not d or c == 1):
      _load(19683,19980)
      sampled = qp(a, q, d, J)
      if sampled is not None:
        return sampled
  b = list(map(int, a))
  return b[::2], b[1::2]
def cP(n, U, c, f):
  d = [[] for _ in range(n)]
  if c:
    any(map(list.append,map(d.__getitem__,U),U))
  elif f:
    e = 1 << X
    for b, a, l in zip(U, U, U):
      d[b].append(l * e + a)
  else:
    for b, a, l in zip(U, U, U):
      d[b].append((l << X) | a)
  return d
def cO(n, m, z, a):
  global heapify, heappop, heappush
  b = z[2]
  l = None
  if b == z[3 * (m // 2) + 2] == z[a - 1]:
    f = z[2:a:3]
    if f.count(b) == m:
      l = int(b)
    del f
  if l is not None:
    _load( 3008, 4677)
  else:
    from _heapq import heapify, heappop, heappush
  e = False
  if l is None and m >= 1024:
    J = z[2:a:3 * (m // 16)]
    e = len(J) - J.count(b"0") - J.count(b"1") - J.count(b"2") <= 1
  c = int(e)
  if (l is None and not e and 3 * n <= m <= 5 * n
      and max(map(len, z[2:a:3 * max(1, m // 24)])) <= 5):
    c = 2
  g = len(b) <= 9 and len(z[a - 1]) <= 9
  if l is not None:
    del z[2:a:3]
  d = cP(n, map(int, z), l is not None, g)
  return d, l, c

def bulk(n, m, F, start, end, Y, b, weights):
  if m >= 16384 and weights and len(weights[0]) >= 10 and weights.count(weights[0]) == len(weights):
    if Y is None or F[max(start,end-64):end].rsplit(None,1)[-1:] == weights[:1]:
      with ro(__file__.rsplit("/", 1)[0]+"/uniform.py", "rb", buffering=0) as source:
        exec(source.read(), globals())
      trial = uniform_rows(n, m, F, start, end, weights[0], b)
      if trial is not None:
        rows, queries = trial
        _load( 3008, 4677)
        return rows, int(weights[0]), 0, queries
  if start or Y is not None:
    F = F[start:end]
  g = 3 * m
  if Y is None:
    z = F.split(None, g)
    b = z.pop().split()
  else:
    z = F.split()
  del F
  d, l, c = cO(n, m, z, g)
  return d, l, c, b

def bu(d):
  V = y
  r = A
  c = [V] * len(d)
  for b, I in enumerate(d):
    g = -1
    f = V
    for e in I:
      a = e & r
      if a == b:
        continue
      if a != g:
        if g != -1:
          return None
        g = a
      if e < f:
        f = e
    c[b] = f
  for b, e in enumerate(c):
    if e != V:
      h = c[e & r]
      if h != V and (h & r) != b:
        return None
  return c
def cH(c, u, O):
  V = y
  r = A
  T = X
  return [0 if b == a else
      e >> T if (e := c[b]) != V and e & r == a else -1
      for b, a in zip(u, O)]

def bD(d, b, C, c, E, l):
  c[b] = E
  if not C or not d[b]:
    return
  j = E + y
  if l == 0:
    i = [b]
    while i:
      g = i.pop()
      C.discard(g)
      if not C:
        break
      for a in d[g]:
        if c[a] >= j:
          c[a] = E
          i.append(a)
  else:
    if not E and l >= 1 << 30 and len(d) >= 4096:
      e = [b]
      m = 0
      k = 127
      for o, g in enumerate(e):
        f = c[g] + l
        for a in d[g]:
          if c[a] >= j:
            c[a] = f
            e.append(a)
        if o == k:
          C.difference_update(e[m:])
          if not C:
            return
          m = len(e)
          k += 128
      return
    h = [b]
    f = E + l
    while h and C:
      n = []
      for g in h:
        C.discard(g)
        if not C:
          break
        for a in d[g]:
          if c[a] >= j:
            c[a] = f
            n.append(a)
      h = n
      f += l
def dq(d, k, l):
  h = {}
  n = len(d)
  if l >= 1 << 30 and n >= 4096 and len(k) > 1:
    for b, w in k.items():
      G = d[b]
      if w and len(G) == 1 and G[0] != b and G[0] in k:
        R = G[0]
        C = k[R] | (w - {b})
        C.discard(R)
        e = h[R] = [y] * n
        bD(d, R, C, e, 0, l)
        c = h[b] = [y] * n
        for a in w:
          L = e[a]
          if L != y:
            c[a] = l + L
        c[b] = 0
        break
  for b, w in k.items():
    if b not in h:
      c = h[b] = [y] * n
      bD(d, b, w, c, 0, l)
  return h

def zero_output(answers):
  if -1 not in answers:
    return b"0\n" * (len(answers)-1) + b"0"
  flags = bytes(map(bool, answers))
  return flags.replace(b"\0", b"0\n").replace(b"\1", b"-1\n")[:-1]

bE = None
def aN(d, b, C, c, E, S, k=True):
  r = A
  B = E + b
  c[b] = B
  if not C or not d[b]:
    return
  i = b + 1
  K = len(C)
  for a in C:
    S[a] = i
  I = d[b]
  if len(I) >= 64:
    if bE is None:
      _load(    0,  450)
    f = bE(I, b, E, c, max(64, len(d) // 4))
  else:
    f = [B]
  while f:
    o = heappop(f)
    g = o & r
    if o != c[g]:
      continue
    if S[g] == i:
      K -= 1
      if not K:
        break
    v = o - g
    for e in d[g]:
      a = e & r
      p = v + e
      if p < c[a]:
        c[a] = p
        if k:
          h = d[a]
          if len(h) <= 1 and S[a] != i:
            if not h:
              continue
            j, = h
            p += j - a
            a = j & r
            if p >= c[a]:
              continue
            c[a] = p
        heappush(f, p)

def dg(d,b,C,c):
 i={a for a in C if not d[a]}
 C.difference_update(i)
 c[b]=b
 f=[]
 r=A
 I=d[b]
 if len(I)>=len(d)//2:
  V=y
  for o in I:
   a=o&r
   if o<c[a]:
    c[a]=o
  for a,G in enumerate(d):
   if not G or a==b or c[a]==V:
    continue
   for e in G:
    if(e&r)!=b:
     f.append(c[a])
     break
 else:
  _load(    0,  450)
  for o in ch(I,b):
   a=o&r
   c[a]=o
   if d[a]:
    f.append(o)
 heapify(f)
 h=None
 while f:
  if not C and h is None:
   h=max((c[a]>>X for a in i),default=0)
  o=heappop(f)
  if h is not None and o>>X>=h:
   break
  g=o&A
  if o!=c[g]:
   continue
  C.discard(g)
  if not C and not i:
   break
  v=o^g
  for e in d[g]:
   a=e&A
   p=v+e
   if p<c[a]:
    c[a]=p
    if d[a]:
     heappush(f,p)

def bt(d):
  c = [y] * len(d)
  f = c.copy()
  r = A
  v = 0
  for g, I in enumerate(d):
    o = v + g
    if o > f[g]:
      return None
    c[g] = o
    b = y
    R = g + 1
    for e in I:
      a = e & r
      if a == R:
        if e < b:
          b = e
      elif a > R:
        p = v + e
        if p < f[a]:
          f[a] = p
    if b == y and R < len(d):
      return None
    v += b - R
  return c

def cL(d, k, x, h, S):
  T = {b: 1 << i for i, b in enumerate(k) if b != x}
  g = None
  if x == 0 and len(d[0]) < 16 and any(e & A == 1 for e in d[0]):
    _load( 6231, 6640)
    g = bt(d)
  if g is None:
    _load( 7201, 7550)
    f, l = dh(d, x, T)
  else:
    f = g
  h[x] = f
  del k[x]
  for b, w in k.items():
    c = [y] * len(d)
    N = T[b]
    if g is None:
      j = {a for a in w if l[a] & N}
    else:
      j = {a for a in w if a >= b}
    aN(d, b, w - j, c, 0, S)
    E = f[b] & ~A
    for a in j:
      c[a] = f[a] - E
    h[b] = c
  return h

def dh(d, x, h):
  c = [y] * len(d)
  b = [0] * len(d)
  c[x] = x
  f = [x]
  while f:
    o = heappop(f)
    g = o & A
    if o != c[g]:
      continue
    v = o ^ g
    r = b[g] | h.get(g, 0)
    b[g] = r
    for e in d[g]:
      a = e & A
      p = v + e
      if p < c[a]:
        c[a] = p
        b[a] = r
        heappush(f, p)
  return c, b

def cY(d, k):
  r = A
  V = y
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

def cZ(d, k):
  r = A
  V = y
  M = 1 + max(max(w, default=b) for b, w in k.items())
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

def cG(d, k):
  h = {}
  T = X
  r = A
  x = f = None
  for b in k:
    if len(d[b]) > 32:
      continue
    for e in d[b]:
      a = e & r
      if (a != b and e >> T <= 1 and a in k
          and len(d[a]) <= 32 and b in d[a]):
        x, f = b, a
        break
    if f is not None:
      break
  if f is not None:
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
    q = ([b], [], [])
    i = []
    v = 0
    while K:
      j, n, o = q
      t = (j.append, n.append, o.append)
      while i and i[0] >> T <= v:
        j.append(heappop(i) & r)
      for g in j:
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
              t[l](a)
            except IndexError:
              heappush(i, (p << T) | a)
      j.clear()
      if n or o:
        q = (n, o, j)
        v += 1
      elif i:
        v = i[0] >> T
      else:
        break
    if b == x and K:
      m = h[x]
      if not m[f]:
        h[f] = m
      else:
        c = h[f] = m.copy()
        c[f] = 0
        s = [f]
        for g in s:
          v = m[g]
          for e in d[g]:
            a = e & r
            p = v + (e >> T)
            if p == c[a]:
              c[a] = p - 1
              s.append(a)
  return h

def sc(d,a):
 with open(__file__.rsplit("/",1)[0]+"/components.py","rb",buffering=0)as source_file:
  exec(source_file.read(),globals())
 return component_labels(d,a,A)

def cN(d, q, b, a, u, t, s, base):
  m = min(1024, u[0])
  if m <= 1:
    return None
  T = X
  r = A
  W = heappop
  D = heappush
  limit_label = base + y
  t[b] = seed_source = base + b
  s[a] = seed_target = base + a
  j = [seed_source]
  l = [seed_target]
  twice = base + base
  i = twice + y
  n = m
  while j and l:
    x, C = j[0], l[0]
    if x + C >= i and (x >> T) + (C >> T) >= i >> T:
      break
    if len(j) <= len(l):
      f, c, B, h = j, t, s, d
    else:
      f, c, B, h = l, s, t, q
    o = W(f)
    g = o & r
    if o is not c[g]:
      continue
    n -= 1
    if not n:
      return None
    v = o - g
    for e in h[g]:
      k = e & r
      p = v + e
      if p < c[k]:
        c[k] = p
        D(f, p)
        z = B[k]
        if z < limit_label:
          w = p + z - 2 * k
          if w < i:
            i = w
  u[0] -= m - n
  return i - twice
def do(d, k):
  l = 0
  for b, w in k.items():
    p = {e & A for e in d[b]}
    l += len(w - p)
  if l < 8:
    return None
  r = A
  g = [[] for _ in d]
  for b, G in enumerate(d):
    for e in G:
      a = e & r
      g[a].append(e - a + b)
  q = max(max(map(len, d)), max(map(len, g)))
  i = 65536 // (1 + q)
  if i <= 1:
    return None
  h = {}
  S = [0] * len(d)
  f = None
  j = False
  base = y * sum(map(len, k.values()))
  m = [base] * len(d)
  o = m.copy()
  for b, w in k.items():
    c = h[b] = [y] * len(d)
    c[b] = b
    if f is not None:
      w = {a for a in w if f[a] == f[b]}
    n = [i]
    for a in w:
      base -= y
      L = cN(d, g, b, a, n, m, o, base)
      if L is None:
        if f is None:
          _load(10387,10557)
          f = sc(d, g)
          w = {a for a in w if f[a] == f[b]}
        if not j:
          _load( 4677, 5493)
          j = True
        c = h[b] = [y] * len(d)
        aN(d, b, w, c, 0, S)
        break
      if L != y:
        c[a] = L + a
  return h

from _signal import ITIMER_VIRTUAL, SIGVTALRM, SIG_IGN, setitimer, signal
class BlockSearchExpired(Exception):
  pass
aR = False
def cV(b, a):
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
      setitimer(ITIMER_VIRTUAL, 0.100)
      return bN(d, k)
    finally:
      aR = False
      setitimer(ITIMER_VIRTUAL, 0)
      signal(SIGVTALRM, SIG_IGN)
  except BlockSearchExpired:
    aR = False
    setitimer(ITIMER_VIRTUAL, 0)
    signal(SIGVTALRM, SIG_IGN)
  _load( 4677, 5493)
  h = {}
  S = [0] * len(d)
  for b, w in k.items():
    c = h[b] = [y] * len(d)
    aN(d, b, w, c, 0, S)
  return h
def bN(d, k):
  h = {}
  i = X + 7
  r = A
  l = 1 << (X + 17)
  j = False
  for b, w in k.items():
    c = h[b] = [l] * len(d)
    c[b] = b
    if not w:
      continue
    f = [[] for _ in range(1024)]
    f[0].append(b)
    if 8 * len(w) >= len(d):
      for G in f:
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
              f[p >> i].append(p)
      K = max(map(c.__getitem__, w)) == l
    else:
      C = [False] * len(d)
      for a in w:
        C[a] = True
      K = len(w)
      for G in f:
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
              f[p >> i].append(p)
        if not K:
          break
    if K:
      if not j:
        _load( 4677, 5493)
        j = True
      c = h[b] = [y] * len(d)
      aN(d, b, w, c, 0, [0] * len(d))
  return h

def cg(d,b,c):
 r=A
 W=heappop
 i=heappush
 if len(d)>=10000 and 0<max(d[b],default=0)<1<<(X+11):
  if'rH'not in globals():
   _load(24028,24940)
  if rH(d,b,c):
   return
 c[b]=b
 f=[b]
 while f:
  o=W(f)
  g=o&r
  if o is not c[g]:
   continue
  v=o-g
  for e in d[g]:
   a=e&r
   p=v+e
   if p<c[a]:
    c[a]=p
    G=d[a]
    if len(G)==1:
     h,=G
     p+=h-a
     a=h&r
     if p>=c[a]:continue
     c[a]=p
     G=d[a]
    if G:i(f,p)

def dc(d, k, x, t):
  n = len(d)
  Q = x if t == 1 else n - 1 - x
  f = list(range(n))
  if t == -1:
    f.reverse()
  f = f[Q:] + f[:Q]
  j = list(range(n - Q, n)) + list(range(n - Q))
  if t == -1:
    j.reverse()
  c = [y] * n
  m = c.copy()
  r = A
  v = 0
  for B, g in enumerate(f):
    o = v + g
    if o > m[g]:
      return None
    c[g] = o
    l = B + 1
    if l == n:
      break
    i = y
    for e in d[g]:
      a = e & r
      z = j[a]
      if z == l:
        if e < i:
          i = e
      elif z > l:
        p = v + e
        if p < m[a]:
          m[a] = p
    if i == y:
      return None
    v += i - f[l]
  h = {x: c}
  u = False
  for b, w in k.items():
    if b == x:
      continue
    C = j[b]
    q = {a for a in w if j[a] < C}
    s = h[b] = [y] * n
    if q:
      if not u:
        _load( 4677, 5493)
        S = [0] * n
        u = True
      aN(d, b, q, s, 0, S)
    s[b] = b
    E = c[b] - b
    for a in w - q:
      s[a] = c[a] - E
  return h

def dn(d, k, x):
  K = set(k)
  K.remove(x)
  P = {x}
  c = [x]
  b = 32
  for g in c:
    for e in d[g]:
      if not b:
        return False
      b -= 1
      a = e & A
      if a not in P:
        P.add(a)
        K.discard(a)
        if not K:
          return True
        c.append(a)
  return False

def cR(d, k, j):
  n = len(d)
  count = len(k)
  i = max(64, n // 4)
  min_targets = min(map(len, k.values()), default=128)
  dense_batch = 2 <= count <= 8 and min_targets >= 128
  if n >= 4096 and dense_batch:
    for x in k:
      R = (x - 1) % n
      if (R in k and len(d[x]) <= 32
          and max([(x - b) % n for b in k]) < count
          and R in [e & A for e in d[x]]):
        _load(14772,15754)
        h = dc(d, k, x, -1)
        if h is not None:
          return h
  if n >= 256 and not d[-1]:
    for g in k:
      if min([e & A for e in d[g][:8]], default=g + 1) <= g:
        break
    else:
      if (count > 1
          and max(map(len, map(d.__getitem__, k))) >= i
          and min_targets >= 128):
        _load( 8133, 8812)
        h = cZ(d, k)
      else:
        _load( 7550, 8133)
        h = cY(d, k)
      if h is not None:
        return h
  f = False
  h = {}
  if dense_batch:
    x = min(k)
    _load(15754,16061)
    if dn(d, k, x):
      _load( 6640, 7201)
      _load( 4677, 5493)
      S = [0] * len(d)
      return cL(d, k, x, h, S)
  a = n >= 4096 and count >= 3 and 8 * min_targets >= n
  for b, w in k.items():
    c = h[b] = [y] * len(d)
    I = d[b]
    if (w and count == 1 and len(I) >= i
        and [not d[e & A] for e in I].count(True) * 2 >= len(I)):
      _load( 5493, 6231)
      dg(d, b, w, c)
    elif (n >= 4096 and len(I) < 64
        and (3 * len(w) >= n
           or a and 5 * len(w) >= n)
        or a and len(I) * 10 >= n
        and len(w) * 2 >= len(I)):
      if "cg" not in globals():
        _load(14330,14772)
      cg(d, b, c)
    else:
      if not f:
        _load( 4677, 5493)
        f = True
        S = [0] * len(d)
      aN(d, b, w, c, 0, S, not j)
    if count > 1 and 8 * (len(w) + 1) < n:
      targets = w | {b}
      h[b] = dict(zip(targets, map(c.__getitem__, targets)))
      del c
  return h
def cJ(d,u,O,l,h):
 f=l is None
 n,q=len(d),len(u)
 if f and q>=64 and q*6>=n:
  r=q//16
  p=[not d[s]or not d[t]for s,t in zip(u[::r],O[::r])]
  if sum(p)*4>=len(p)and len(set(u))>=max(64,(n+23)//24):
   with ro(__file__.rsplit("/",1)[0]+"/sinks.py","rb",buffering=0) as source:
    exec(source.read(),globals())
   return dv(d,u,O)
 g=[-1]*q
 k={}
 for e,b in enumerate(u):
  a=O[e]
  if b==a:g[e]=0
  else:
   if not(G:=k.get(b)):
    G=k[b]=[]
   G.append((a,e))
 if f and n>=8192 and len(k)>=64:
  _load(18729,19027)
  if(j:=dy(d,k,u,O,g)):
   return j
 if f and k:_load( 4677, 5493)
 c=[y]*n
 S=[0]*n if f else None
 E=0
 for b,w in k.items():
  C={a for a,_ in w}
  i=E
  E-=y
  if f:aN(d,b,C,c,E,S)
  else:bD(d,b,C,c,E,l)
  for a,e in w:
   if(L:=c[a])<i:
    g[e]=(L-E)>>h
 return g

def dy(d,k,u,O,a):
 with ro(__file__.rsplit("/",1)[0]+"/many.py","rb",buffering=0) as source:
  many_code=source.read()
 if len(u)<=4096:
  exec(many_code[:786],globals())
  cX(d,k,u,O)
 if len(k)>=64 and max(map(len,map(d.__getitem__,k)))<64:
  exec(many_code[786:],globals())
  return dx(d,k,a)

def cI(d,u,O,f,l,e):
 g=X
 if len(f)==1:
  b,=f
  k={b:set(O)}
 else:
  k={b:set()for b in f}
  any(map(set.add,map(k.__getitem__,u),O))
 any(map(set.discard,k.values(),k))
 if e==1:
  _load( 8812,10387)
  h=cG(d,k)
  g=0
 elif e==2 and min(map(len,k.values()),default=128)>=128:
  _load(12444,14330)
  h=cS(d,k)
 else:
  h=None
  if(len(d)>=1024 and 2<=len(k)<=8
    and 8<=sum(map(len,k.values()))<=64):
   _load(10557,12444)
   h=do(d,k)
  if h is None:
   _load(16061,17937)
   h=cR(d,k,e==2)
 if len(h)==1:
  c=next(iter(h.values()))
  return[-1 if(L:=c[a])==y else L>>g
    for a in O]
 return[-1 if(L:=h[b][a])==y else L>>g
   for b,a in zip(u,O)]

def qp(a, q, d, J):
  u = None
  c = a[::2]
  B = a[0]
  if len(J) == 1 and c.count(B) == q:
    u = [int(B)] * q
  elif not d:
    e = {b: int(b) for b in J}
    try:
      u = list(map(e.__getitem__, c))
    except KeyError:
      pass
  if u is not None:
    return u, list(map(int, a[1::2]))

def cI(d,u,O,e,l,f):
 if len(e)==1:
  b,=e
  k={b:set(O)}
 else:
  k={b:set()for b in e}
  any(map(set.add,map(k.__getitem__,u),O))
 any(map(set.discard,k.values(),k))
 h=dq(d,k,l)
 if len(h)==1:
  c=next(iter(h.values()))
  return[-1 if(L:=c[a])==y else L
    for a in O]
 return[-1 if(L:=h[b][a])==y else L
   for b,a in zip(u,O)]

def dp(data, q, start, end):
  if q >= 16384:
    middle = end - 2*q
    sampled = data[middle-2048:middle].split(b"\n")[1:-1]
    if len(set(sampled)) * 2 <= len(sampled):
      packed = replay_blocks(data, q, start, end)
      if packed is not None:
        return packed
  length = 12 * q
  while True:
    left = max(start, end - length)
    lines = data[left:end].rsplit(b"\n", q + 1)
    if len(lines) == q + 2:
      break
    if left == start:
      return
    length *= 2
  Y = lines
  edge_end = left + len(Y.pop(0))
  Y.pop()
  a = dict.fromkeys(Y)
  tokens = b" ".join(a).split()
  if len(tokens) != 2 * len(a) or any(len(line.split(None, 2)) != 2 for line in a):
    return
  return Y, a, edge_end, tokens
def replay_blocks(data, q, start, end):
  lines = [None] * q
  unique = {}
  intern = unique.setdefault
  remaining = q
  right = end - 1
  while remaining:
    left = max(start, right - 16384)
    if left > start:
      boundary = data.rfind(b"\n", start, left)
      left = start if boundary < 0 else boundary
    block = data[left:right].rsplit(b"\n", remaining)
    count = len(block) - 1
    if not count:
      return
    remaining -= count
    lines[remaining:remaining+count] = [intern(line,line) for line in block[1:]]
    right = left + len(block[0])
  keys = dict.fromkeys(unique)
  tokens = b" ".join(keys).split()
  if len(tokens) != 2 * len(keys) or any(len(line.split(None, 2)) != 2 for line in keys):
    return
  return lines, keys, right, tokens
def df(path, answers, lines, unique):
  formatted = {line: b"%d" % answer for line, answer in zip(unique, answers)}
  lookup = formatted.__getitem__
  with open(path, "wb") as output:
    for start in range(0, len(lines), 1024):
      if start:
        output.write(b"\n")
      output.write(b"\n".join(map(lookup, lines[start:start+1024])))
  posix._exit(0)

def cQ(n, m, F, f, start, end):
  parsed = None
  d = [[] for _ in range(n)]
  o = 3 * m
  p = 3 * (m // 16)
  r = 3 * max(1, m // 24)
  s = 3 * n <= m <= 5 * n
  k = 0
  h = True
  u = 1 << X
  q = bytes((10,))
  E = 0
  Q = start
  i = end
  g = None
  while E < o:
    j = Q + 16384
    if j < i:
      j = F.rfind(q, Q, j) + 1
      if j <= Q:
        j = token_end(F, Q, min(i, Q + 16384), i)
    c = F[Q:j].split()
    if g:
      c[:0] = g
      g = None
    K = o - E
    e = len(c)
    if e >= K:
      if f is None:
        sources, targets = [], []
        source_cache = {}
        extra = c[K:]
        end = j
        while True:
          take = len(extra) & ~1
          a = extra[:take:2]
          for key in dict.fromkeys(a):
            if key not in source_cache:
              source_cache[key] = int(key)
          sources.extend(map(source_cache.__getitem__, a))
          targets.extend(map(int, extra[1:take:2]))
          if end == i:
            break
          start = end
          end = min(i, start + 32768)
          if end < i:
            end = token_end(F, start, end, i)
          extra = extra[take:] + F[start:end].split()
        parsed = sources, targets
      del c[K:]
      e = K
    elif v := e % 3:
      e -= v
      g = c[e:]
      del c[e:]
    if k <= 1:
      J = c[(2 - E) % p::p]
      k += len(J) - J.count(b"0") - J.count(b"1") - J.count(b"2")
    if s and h:
      J = c[(2 - E) % r::r]
      h = max(map(len, J), default=0) <= 5
    U = map(int, c)
    for b, a, l in zip(U, U, U):
      d[b].append(l * u + a)
    del U, c
    E += e
    Q = j
  t = 1 if k <= 1 else 2 if s and h else 0
  return d, f, t, parsed

def token_end(data, start, end, size):
  stop = data.rfind(b"\n", start, end) + 1
  if stop > start:
    return stop
  while end < size and data[end] not in b" \t\r\n\v\f":
    end += 1
  return end

_road_blocks_failed = False
def rH(d, b, c):
  global _road_blocks_failed
  if _road_blocks_failed:
    return False
  T = X
  r = A
  i = T + 7
  if any(len(G) > 16 or max(G, default=0) >= 1 << (T + 15)
       for G in d[::max(1, len(d) // 16)]):
    return False
  h = 3 * len(d)
  f = [[] for _ in range(1024)]
  c[b] = b
  f[0].append(b)
  try:
    for bucket in f:
      for o in bucket:
        g = o & r
        if o is not c[g]:
          continue
        G = d[g]
        degree = len(G)
        h -= 1 + degree
        if degree > 64 or h < 0:
          _road_blocks_failed = True
          c[:] = [y] * len(d)
          return False
        base = o - g
        for e in G:
          a = e & r
          p = base + e
          if p < c[a]:
            f[p >> i].append(p)
            c[a] = p
  except IndexError:
    _road_blocks_failed = True
    c[:] = [y] * len(d)
    return False
  return True

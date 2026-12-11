def dense_agenda(d, k, i, h):
  r, T = A, X
  f = 262144
  for b, w in k.items():
    h[b] = b
    c = [b]
    for o in c:
      g = o & r
      if o is not h[g]:
        continue
      G = d[g]
      f -= len(G) + 1
      if f < 0:
        return False
      base = o - g
      for e in G:
        a = e & r
        p = base + e
        if p < h[a]:
          h[a] = p
          c.append(p)
    for a, j in w:
      L = h[a]
      if L is not y:
        i[j] = L >> T
    for o in c:
      h[o & r] = y
  return True
def dv(d, u, O):
  n = len(d)
  r = A
  T = X
  h = [-1] * len(u)
  k = {}
  from itertools import chain as chain_rows
  incoming = set(map(r.__and__, chain_rows.from_iterable(d)))
  for i, (b, a) in enumerate(zip(u, O)):
    if b == a:
      h[i] = 0
    elif d[b] and a in incoming:
      k.setdefault(b, []).append((a, i))
  c = [y] * n
  if len(u) >= n and len(k) >= 64:
    if dense_agenda(d, k, h, c):
      return h
    c = [y] * n
  for b, w in k.items():
    C = {a for a, _ in w}
    c[b] = b
    f = [b]
    touched = [b]
    while f:
      o = heappop(f)
      g = o & r
      if o is not c[g]:
        continue
      if g in C:
        C.remove(g)
        if not C:
          break
      base = o - g
      for e in d[g]:
        a = e & r
        p = base + e
        if p < c[a]:
          touched.append(a)
          c[a] = p
          heappush(f, p)
    for a, i in w:
      L = c[a]
      if L is not y:
        h[i] = L >> T
    for g in touched:
      c[g] = y
  return h

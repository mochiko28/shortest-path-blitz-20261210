def dense_agenda(d, k, j, h, O):
  r, T = A, X
  c = 262144
  credit = 1024 - c
  C = bytearray(len(d))
  for b, w in k:
    count = len(w)
    credit += (count if count < 64 else 64) * 8
    M = -credit if credit < 0 else 0
    h[b] = b
    C[b] = 1
    f = [b]
    for g in f:
      C[g] = 0
      G = d[g]
      c -= len(G) + 1
      if c < M:
        return b, w
      base = h[g] - g
      for e in G:
        a = e & r
        p = base + e
        if p < h[a]:
          h[a] = p
          if not C[a]:
            C[a] = 1
            f.append(a)
    for i in w:
      L = h[O[i]]
      if L is not y:
        j[i] = L >> T
    for g in f:
      h[g] = y
  return None
def dv(d, u, O):
  n = len(d)
  r = A
  T = X
  h = [-1] * len(u)
  k = []
  by_source = [None] * n
  from itertools import chain as chain_rows
  incoming = set(map(r.__and__, chain_rows.from_iterable(d)))
  for i, (b, a) in enumerate(zip(u, O)):
    if b == a:
      h[i] = 0
    elif d[b] and a in incoming:
      w = by_source[b]
      if w is None:
        w = by_source[b] = []
        k.append((b, w))
      w.append(i)
  c = [y] * n
  pending_groups = k
  if len(u) >= n and len(k) >= 64:
    pending_groups = iter(pending_groups)
    interrupted = dense_agenda(d, pending_groups, h, c, O)
    if interrupted is None:
      return h
    c = [y] * n
    pending_groups = chain_rows((interrupted,), pending_groups)
  for b, w in pending_groups:
    C = set(map(O.__getitem__, w))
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
    for i in w:
      L = c[O[i]]
      if L is not y:
        h[i] = L >> T
    for g in touched:
      c[g] = y
  return h

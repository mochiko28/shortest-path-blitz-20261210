def dense_agenda(d, k, i, h):
  r, T = A, X
  c = 262144
  credit = 1024 - c
  for b, w in k:
    count = len(w)
    credit += (count if count < 64 else 64) * 8
    M = -credit if credit < 0 else 0
    h[b] = b
    f = [b]
    for o in f:
      g = o & r
      if o is not h[g]:
        continue
      G = d[g]
      c -= len(G) + 1
      if c < M:
        return b, w
      base = o - g
      for e in G:
        a = e & r
        p = base + e
        if p < h[a]:
          h[a] = p
          f.append(p)
    for a, j in w:
      L = h[a]
      if L is not y:
        i[j] = L >> T
    for o in f:
      h[o & r] = y
  return None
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
  pending_groups = k.items()
  if len(u) >= n and len(k) >= 64:
    pending_groups = iter(pending_groups)
    interrupted = dense_agenda(d, pending_groups, h, c)
    if interrupted is None:
      return h
    c = [y] * n
    pending_groups = chain_rows((interrupted,), pending_groups)
  for b, w in pending_groups:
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

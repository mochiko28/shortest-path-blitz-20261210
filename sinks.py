def dv(d, u, O):
  n = len(d)
  r = A
  T = X
  i = [-1] * len(u)
  k = {}
  from itertools import chain as chain_rows
  incoming = set(map(r.__and__, chain_rows.from_iterable(d)))
  for h, (b, a) in enumerate(zip(u, O)):
    if b == a:
      i[h] = 0
    elif d[b] and a in incoming:
      k.setdefault(b, []).append((a, h))
  c = [y] * n
  for b, w in k.items():
    C = {a for a, _ in w}
    c[b] = b
    f = [b]
    touched = [b]
    while f:
      o = heappop(f)
      g = o & r
      if o != c[g]:
        continue
      if g in C:
        C.remove(g)
        if not C:
          break
      base = o - g
      for e in d[g]:
        a = e & r
        p = base + e
        old = c[a]
        if p < old:
          if old == y:
            touched.append(a)
          c[a] = p
          heappush(f, p)
    for a, h in w:
      L = c[a]
      if L != y:
        i[h] = L >> T
    for g in touched:
      c[g] = y
  return i

def mH(d, k, i):
  if any(max(G, default=0) >= 1 << (X + 10)
       for G in d[::max(1, len(d) // 16)]):
    return False
  r = A
  T = X
  l = T + 8
  V = y
  h = [V] * len(d)
  c = [[] for _ in range(64)]
  f = min(7 * len(d), 4 * len(i))
  try:
    for b, w in k.items():
      h[b] = b
      touched = [b]
      c[0].append(b)
      for bucket in c:
        if not bucket:
          continue
        for o in bucket:
          g = o & r
          if h[g] is not o:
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
              c[p >> l].append(p)
              h[a] = p
              touched.append(a)
        bucket.clear()
      for a, j in w:
        L = h[a]
        if L is not V:
          i[j] = L >> T
      for g in touched:
        h[g] = V
  except IndexError:
    return False
  return True

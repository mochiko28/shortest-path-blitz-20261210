import posix
import sys
ro=open
def W(p, a):
  with open(p, "wb") as out:
    out.write(a)
  posix._exit(0)
S='''def T(n, m, b):
  U = map(int, b.split())
  G = [[] for _ in range(n)]
  k = (n - 1).bit_length()
  A = (1 << k) - 1
  inf = 10**18 << k
  for _,s,t,w in zip(range(m),U,U,U):G[s].append(w<<k|t)
  pairs = list(zip(U, U))
  L = {}
  B = 4096
  for s in {s for s, t in pairs if s != t}:
    d = L[s] = [inf] * n
    d[s] = s
    P = [s]
    for key in P:
      u = key & A
      if key!=d[u]:continue
      row = G[u]
      B -= len(row) + 1
      if B<0:return
      for e in row:
        v = e & A
        val = key - u + e
        if val < d[v]:
          d[v] = val
          P.append(val)
  return [0 if s == t else -1 if (x := L[s][t]) == inf else x >> k
          for s, t in pairs]
'''
def M():
  if len(sys.argv) > 1:
    i, out = sys.argv[1:]
  else:
    N, = posix.listdir("/input")
    i, out = "/input/" + N, "/output/" + N[:-3] + ".out"
  with open(i, "rb") as f:
    n,m,q=map(int,f.readline().split())
    b=f.read()
  if not m:
    it = iter(b.split())
    W(out, b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(it, it)]))
  if n <= 128 and m <= 256 and q <= 128:
    exec(S,globals())
    if (R := T(n, m, b)) is not None:
      W(out, "\n".join(map(str, R)).encode())
  import gc
  gc.disable()
  p=sys.argv[0]
  global _parts,_job
  _parts=ro(p[:p.rfind("/")+1]+"solver.py","rb").read()
  exec(_parts[:2462],globals())
  _job=n,m,q,b,out
  del b
  D()
if __name__ == "__main__":
  M()

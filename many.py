def cX(d, k, u, O):
  J = range(0, len(u), max(1, len(u) // 16))
  if sum(abs(u[i] - O[i]) > 256 for i in J) * 2 < len(J):
    return
  r = A
  for g in range(0, len(d), max(1, len(d) // 32)):
    if any(abs((e & r) - g) > 256 for e in d[g]):
      return
  c = []
  Q = j = 0
  for g, G in enumerate(d):
    for e in G:
      a = e & r
      if a > j:
        j = a
      elif a < Q:
        while c and c[-1] > a:
          c.pop()
        Q = c[-1] if c else 0
    if g == j:
      Q = j = g + 1
      c.append(Q)
  if len(c) == 1:
    return
  f = [0] * len(d)
  for h, M in enumerate(c):
    Q = c[h - 1] if h else 0
    f[Q:M] = [h] * (M - Q)
  for b, w in list(k.items()):
    l = [(a, H) for a, H in w
         if f[a] == f[b]]
    if l:
      k[b] = l
    else:
      del k[b]
def dx(d,k,h):
 if len(h)>=8192 and len(h)>=64*len(k):
  with ro(__file__.rsplit("/",1)[0]+"/many_buckets.py","rb",buffering=0) as source:
   exec(source.read(),globals())
  if mH(d,k,h):
   return h
 r=A
 T=X
 c=[y]*len(d)
 S=[0]*len(d)
 W=heappop
 m=heappush
 for b,w in k.items():
  if not d[b]:
   continue
  i=b+1
  K=0
  for a,_ in w:
   if S[a]!=i:
    S[a]=i
    K+=1
  c[b]=b
  f=[b]
  touched=[b]
  while f:
   o=W(f)
   g=o&r
   if o is not c[g]:
    continue
   if S[g]==i:
    K-=1
    if not K:
     break
   base=o-g
   for e in d[g]:
    a=e&r
    p=base+e
    if p<c[a]:
     c[a]=p
     touched.append(a)
     j=d[a]
     if len(j)<=1 and S[a]!=i:
      if not j:
       continue
      l,=j
      p+=l-a
      a=l&r
      if p>=c[a]:
       continue
      c[a]=p
      touched.append(a)
     m(f,p)
  for a,n in w:
   L=c[a]
   if L is not y:
    h[n]=L>>T
  for g in touched:
   c[g]=y
 return h




































































































































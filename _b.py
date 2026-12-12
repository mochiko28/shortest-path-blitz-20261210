from gc import disable
from _heapq import heappop, heappush, heapreplace
from _collections import deque, defaultdict

def search(s,need,g,inf,mask,sparse):
  n=len(g)
  d=defaultdict(lambda:inf) if sparse else [inf]*(n+1)
  d[n]=0
  d[s]=x=u=s
  h=[inf]
  left=len(need) if need and all(map(g.__getitem__,need)) else 0
  row=g[s]
  eager=not need
  while True:
    if left and u in need:
      left-=1
      if not left:
        return d
    base=x-u
    pend=inf
    for e in row:
      v=e&mask
      z=base+e
      while z<d[v]:
        fresh=eager and d[v]==inf
        d[v]=z
        tail=g[v]
        if not tail:
          break
        if fresh and len(tail)==1:
          z+=tail[0]-v
          v=z&mask
          continue
        if z<pend:
          if pend!=inf:
            heappush(h,pend)
          pend,pv=z,v
        else:
          heappush(h,z)
        break
    if pend!=inf:
      if pend<=h[0]:
        x,u=pend,pv
        row=g[u]
        continue
      x=heapreplace(h,pend)
    else:
      x=heappop(h)
    u=x&mask
    while x!=d[u]:
      if x==inf:
        return d
      x=heappop(h)
      u=x&mask
    row=g[u]

def breadth(s,g,w):
  d=[-1]*len(g)
  d[s]=0
  queue=[s]
  for u in queue:
    z=d[u]+w
    for v in g[u]:
      if d[v]<0:
        d[v]=z
        queue.append(v)
  return d

def paired(n,edges,src,dst):
  other=[-1]*n
  costs=[10**20]*n
  it=map(int,edges)
  for u,v,w in zip(it,it,it):
    if u!=v:
      if other[u] not in (-1,v) or other[v] not in (-1,u):
        return
      other[u],other[v]=v,u
      costs[u]=min(w,costs[u])
  values=[str(w) if w<10**20 else '-1' for w in costs]
  return ('0' if s==t else values[s] if other[s]==t else '-1'
          for s,t in zip(map(int,src),map(int,dst)))

def between(t,g,rev,inf,mask,state):
  a,f=state
  b,h={t:t},[t]
  best=a[t]-t if t in a else inf
  gap=~mask
  while f and h and (f[0]&gap)+(h[0]&gap)<best:
    if len(f)>len(h):
      f,h,a,b,g,rev=h,f,b,a,rev,g
    x=heappop(f)
    u=x&mask
    if x!=a[u]:
      continue
    base=x-u
    for e in g[u]:
      v=e&mask
      z=base+e
      if z<a.get(v,inf):
        a[v]=z
        heappush(f,z)
        y=b.get(v,inf)
        if y<inf:
          best=min(best,z+y-2*v)
  return best

def solve(n,m,q,tokens,emit):
  disable()
  shift=n.bit_length()
  scale=1<<shift
  mask=scale-1
  inf=(1<<62)*scale+n
  end=3+3*m
  src,dst=tokens[end::2],tokens[end+1::2]
  keys=set(src)
  edges=tokens[3:end]
  if len(keys)>64:
    answers=paired(n,edges,src,dst)
    if answers is not None:
      emit('\n'.join(answers))
  g=[[] for _ in range(n)]
  if len(keys)<=12 and edges[2::3].count(edges[2])==m:
    deque(map(list.append,map(g.__getitem__,map(int,edges[::3])),
              map(int,edges[1::3])),maxlen=0)
    w=int(edges[2])
    tables={s:breadth(s,g,w) for s in set(map(int,keys))}
    rows={raw:tables[int(raw)] for raw in keys}
    answers=map(list.__getitem__,map(rows.__getitem__,src),map(int,dst))
    emit('\n'.join(map(str,answers)))
  few=len(keys)<=12 and q>=512
  pairs=set(zip(src,dst)) if few and len(set(dst[:128]))<=32 else ()
  it=map(int,edges)
  narrow=0<len(pairs)<=64
  rev=[[] for _ in g] if narrow and n<=12000 else []
  if rev:
    for u,v,w in zip(it,it,it):
      z=w*scale
      g[u].append(z+v)
      rev[v].append(z+u)
  else:
    for u,v,w in zip(it,it,it):
      g[u].append(w*scale+v)
  if narrow:
    values={a:{} for a in keys}
    states={}
    for s in set(map(int,keys)):
      states[s]=({s:s},[s]) if rev else search(s,{int(b) for a,b in pairs if int(a)==s},g,inf,mask,False)
    for a,b in sorted(pairs):
      s,t=int(a),int(b)
      x=(0 if s==t else between(t,g,rev,inf,mask,states[s])) if rev else states[s][t]
      values[a][b]='-1' if x==inf else str(x>>shift)
    emit('\n'.join(map(dict.__getitem__,map(values.__getitem__,src),dst)))
  if few and not pairs:
    tables={s:search(s,(),g,inf,mask,False) for s in set(map(int,keys))}
    rows={raw:tables[int(raw)] for raw in keys}
    answers=map(list.__getitem__,map(rows.__getitem__,src),map(int,dst))
  else:
    groups=defaultdict(list)
    deque(map(list.extend,map(groups.__getitem__,map(int,src)),zip(map(int,dst),range(q))),maxlen=0)
    answers=[inf]*q
    sparse=len(groups)>32
    for s,pairs in groups.items():
      targets=pairs[::2]
      d=search(s,set(targets),g,inf,mask,sparse)
      deque(map(answers.__setitem__,pairs[1::2],map(d.__getitem__,targets)),maxlen=0)
  emit('\n'.join('-1' if x==inf else str(x>>shift) for x in answers))

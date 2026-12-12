import posix,sys
path,out=sys.argv[1:] or (0,1)
def emit(s):
  open(out,'w').write(s)
  posix._exit(0)

if not path:
  env=posix.environ.get
  folder=env(b'MAKEFUN_INPUT_DIR',b'/input')
  try:
    name,=posix.listdir(folder)
    path=folder+b'/'+name
    out=env(b'MAKEFUN_OUTPUT_DIR',b'/output')+b'/'+name[:-3]+b'.out'
  except FileNotFoundError:
    pass
tokens=open(path,'rb').read().split()
it=map(int,tokens)
n,m,q=next(it),next(it),next(it)
if not m:
  result='\n'.join('0' if s==t else '-1' for s,t in zip(it,it))
elif n<129 and m+q<151:
  edges=[(next(it),next(it),next(it)) for _ in range(m)]
  ans=[]
  for s,t in zip(it,it):
    d=[10**20]*n
    d[s]=0
    for _ in range(m):
      old=d[:]
      for u,v,w in edges:
        if (x:=d[u]+w)<d[v]:
          d[v]=x
      if old==d:
        break
    ans.append(str(d[t] if d[t]<10**20 else -1))
  result='\n'.join(ans)
else:
  sys.path.insert(0,__file__.rpartition('/')[0])
  from _b import solve
  solve(n,m,q,tokens,emit)
emit(result)

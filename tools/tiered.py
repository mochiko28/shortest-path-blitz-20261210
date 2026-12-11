"""Lay out the C23 dispatcher and its demand-compiled source in one file."""
import ast
from pathlib import Path
import re
from io import StringIO
import tokenize


def shorten_front(text):
    long_names = 'write path data tiny body values graph bits mask pending budget labels dist edge main inp name ans'.split()
    short_names = 'W p a T b U G k A P B L d e M i N R'.split()
    names = dict(zip(long_names, short_names, strict=True))
    lines = text.splitlines(keepends=True)
    tokens = list(tokenize.generate_tokens(StringIO(text).readline))
    for previous, token in reversed(list(zip(tokens, tokens[1:]))):
        if previous.string != '.' and token.type == tokenize.NAME and token.string in names:
            row, first = token.start
            line = lines[row - 1]
            lines[row - 1] = line[:first] + names[token.string] + line[token.end[1]:]
    return ''.join(lines).replace('\n\n', '\n')


def split_uniform(source):
    first = source.index("cr = '''")
    last = source.index("cA = '''", first)
    body = source[first:last]
    before, conditional = body.split('  if l is not None:\n    h = dq(d, k, l)\n  elif ad == 1:', 1)
    conditional, after = conditional.split('  if len(h) == 1:', 1)
    assert before.startswith("cr = '''\ndef cI")
    generic = before.replace('  ax = X if l is None else 0\n', '  ax = X\n')
    generic += '  if ad == 1:' + conditional + '  if len(h) == 1:' + after
    uniform = before.replace("cr = '''", "cU = '''", 1).replace('  ax = X if l is None else 0\n', '')
    uniform += '  h = dq(d, k, l)\n  if len(h) == 1:' + after.replace('L >> ax','L')
    source = source[:first] + generic + uniform + source[last:]
    source = source.replace('    exec(cr, globals())\n',
                            '    if l is None:\n      exec(cr, globals())\n    else:\n      exec(cU, globals())\n')
    return source


def build(source):
    source = split_uniform(source)
    payloads = {node.targets[0].id: node.value.value
                for node in ast.parse(source).body if isinstance(node, ast.Assign)}
    # The front supplies the bounded small-graph agenda. Query preparation is
    # needed whenever the back tier runs, so compile it with its dispatcher.
    del payloads['cC']
    dispatcher = source[source.index('def bL('):source.index("cC = '''")]
    dispatcher += source[source.index('def D():'):source.index('if __name__')]
    dispatcher = re.sub(r'def D\(\):.*?(?=  import gc)', '''def D(n, m, q, F, bo):
  global X, A, y, heapify, heappop, heappush
''', dispatcher, flags=re.S)
    dispatcher = re.sub(r'  if n <= 128.*?(?=  Y = None)', '', dispatcher, flags=re.S)
    dispatcher = payloads.pop('cA').lstrip('\n') + dispatcher.replace('  exec(cA, globals())\n', '')

    calls = re.compile(r'exec\((\w+), globals\(\)\)')
    marker = re.compile(r'@(\w+)@')

    def defer(match):
        return f'_load(@{match[1]}@)'

    dispatcher = calls.sub(defer, dispatcher)
    dispatcher = dispatcher.replace('def D(n, m, q, F, bo):', 'def D():')
    dispatcher = dispatcher.replace('  import gc\n  gc.disable()\n', '  n,m,q,F,bo=globals().pop("_job")\n')
    payloads = {name: calls.sub(defer, text) for name, text in payloads.items()}
    offsets = {}
    start = 0
    for name, text in payloads.items():
        end = start + len(marker.sub(' ' * 11, text).encode())
        offsets[name] = start, end
        start = end

    def fill(match):
        start, end = offsets[match[1]]
        return f'{start:>5},{end:>5}'

    heavy = '_base = 0000\ndef _load(a,b):exec(_parts[_base+a:_base+b],globals())\n'
    heavy += marker.sub(fill, dispatcher)
    size = len(heavy.encode())
    assert 1000 <= size < 10000
    heavy = heavy.replace('0000', str(size), 1)
    heavy += ''.join(marker.sub(fill, text) for text in payloads.values())

    front = Path(__file__).with_name('front.py.in').read_text()
    front = front.replace('@load@', f'''import gc
  gc.disable()
  p=sys.argv[0]
  global _parts,_job
  _parts=ro(p[:p.rfind("/")+1]+"solver.py","rb").read()
  exec(_parts[:{size}],globals())
  _job=n,m,q,b,out
  del b
  D()''')
    front = front.replace('import sys\n', 'import sys\nro=open\n', 1)
    front = shorten_front(front)
    begin, end = front.index('def T('), front.index('def M(')
    front = front[:begin] + "S='''\n" + front[begin:end] + "'''\n" + front[end:]
    front = front.replace('    if (R := T', '    exec(S,globals())\n    if (R := T')
    front = front.replace("S='''\n", "S='''", 1)
    front = front.replace('  for _,s,t,w in zip(range(m),U,U,U):\n    G[s].append((w << k) | t)',
                          '  for _,s,t,w in zip(range(m),U,U,U):G[s].append(w<<k|t)')
    front = front.replace('      if key != d[u]:\n        continue', '      if key!=d[u]:continue')
    front = front.replace('      if B < 0:\n        return', '      if B<0:return')
    front = front.replace('    n, m, q = map(int, f.readline().split())\n    b = f.read()',
                          '    n,m,q=map(int,f.readline().split())\n    b=f.read()')
    return front, heavy

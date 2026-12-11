"""Lay out the C23 dispatcher and its demand-compiled source in one file."""
import ast
from pathlib import Path
import re
from io import StringIO
from string import ascii_letters
import symtable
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


def compact_locals(text):
    # Quote deferred range markers so the generated source can be parsed.
    text = re.sub(r"(@\w+@)", r"'\1'", text)
    tree = ast.parse(text)
    table = symtable.symtable(text, '', 'exec')
    symbols = {child.get_lineno(): child for child in table.get_children()}
    lines = text.splitlines(True)
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        start = node.lineno - 1
        block = ''.join(lines[start:node.end_lineno])
        tokens = list(tokenize.generate_tokens(StringIO(block).readline))
        used = {tok.string for tok in tokens if tok.type == tokenize.NAME}
        table = symbols[node.lineno]
        # The current generated functions call one another positionally.
        names = sorted((s.get_name() for s in table.get_symbols()
                        if s.is_local() and len(s.get_name()) == 2),
                       key=lambda name: (-block.count(name), name))
        available = (name for name in ascii_letters if name not in used)
        aliases = dict(zip(names, available))
        for previous, tok in reversed(list(zip(tokens, tokens[1:]))):
            if tok.type == tokenize.NAME and previous.string != '.' and tok.string in aliases:
                row, col = tok.start
                line = lines[start + row - 1]
                lines[start + row - 1] = line[:col] + aliases[tok.string] + line[tok.end[1]:]
    return re.sub(r"'(@\w+@)'", r"\1", ''.join(lines))


def fit_payload(text, size):
    # Preserve deferred ranges recorded in the dispatcher.
    # Remove optional whitespace while keeping line breaks for tracebacks.
    quoted = re.sub(r"(@\w+@)", r"'\1'", text)
    lines = quoted.splitlines(keepends=True)
    tokens = list(tokenize.generate_tokens(StringIO(quoted).readline))
    for previous, token in reversed(list(zip(tokens, tokens[1:]))):
        row, first = previous.end
        token_row, last = token.start
        if row != token_row or first >= last:
            continue
        if previous.type in (tokenize.INDENT, tokenize.DEDENT, tokenize.NEWLINE, tokenize.NL):
            continue
        if not previous.string or not token.string:
            continue
        if previous.string[-1].isalnum() and token.string[0].isalnum():
            continue
        if previous.type == tokenize.NAME and token.type == tokenize.NAME:
            continue
        lines[row - 1] = lines[row - 1][:first] + lines[row - 1][last:]
    text = re.sub(r'^ +', lambda match: ' ' * (len(match[0]) // 2), ''.join(lines), flags=re.M)
    text = re.sub(r"'(@\w+@)'", r"\1", text)
    used = len(re.sub(r'@\w+@', ' ' * 11, text).encode())
    if used > size:
        raise ValueError(f'payload uses {used} bytes of its {size}-byte slice')
    return text + '\n' * (size - used)


def build(source):
    source = split_uniform(source)
    payloads = {node.targets[0].id: node.value.value
                for node in ast.parse(source).body if isinstance(node, ast.Assign)}
    # The front supplies the bounded small-graph agenda. Query preparation is
    # needed whenever the back tier runs, so compile it with its dispatcher.
    del payloads['cC']
    sinks = payloads.pop('du').lstrip('\n')
    many_buckets = compact_locals(payloads.pop('mB')).lstrip('\n')
    component = compact_locals(payloads.pop('dz')).lstrip('\n')
    heap = compact_locals(payloads.pop('dw')).lstrip('\n')
    heap = heap.replace('exec(mB, globals())',
        'exec(ro(__file__.rsplit("/",1)[0]+"/many_buckets.py","rb").read(),globals())')
    more = component + fit_payload(heap, 1008)
    boundary = len(component.encode())
    # Read the two payloads together. If component filtering rejects every
    # group, the weighted heap stays uncompiled.
    wrapper = payloads['co']
    wrapper = wrapper.replace('  exec(dz, globals())',
        '  many_code = ro(__file__.rsplit("/",1)[0]+"/many.py","rb").read()')
    wrapper = wrapper.replace('    cX(', f'    exec(many_code[:{boundary}],globals())\n    cX(')
    wrapper = wrapper.replace('    exec(dw, globals())',
        f'    exec(many_code[{boundary}:],globals())')
    payloads['co'] = wrapper
    dispatcher = source[source.index('def D():'):source.index('if __name__')]
    dispatcher = re.sub(r'def D\(\):.*?(?=  import gc)', '''def D(n, m, q, F, bo):
  global X, A, y, heapify, heappop, heappush
''', dispatcher, flags=re.S)
    dispatcher = re.sub(r'  if n <= 128.*?(?=  Y =)', '', dispatcher, flags=re.S)
    # The front already owns output and process exit.
    dispatcher = re.sub(r'  bL\((\w+), (\w+)\)\n  posix\._exit\(0\)', r'  W(\1, \2)', dispatcher)
    dispatcher = payloads.pop('cA').lstrip('\n') + dispatcher.replace('  exec(cA, globals())\n', '')

    calls = re.compile(r'exec\((\w+), globals\(\)\)')
    marker = re.compile(r'@(\w+)@')

    def defer(match):
        return f'_load(@{match[1]}@)'

    dispatcher = calls.sub(defer, dispatcher)
    dispatcher = dispatcher.replace('def D(n, m, q, F, bo):', 'def D():')
    dispatcher = dispatcher.replace('  import gc\n  gc.disable()\n', '  n,m,q,F,bo=globals().pop("_job")\n')
    sink_load = 'exec(ro(__file__.rsplit("/",1)[0]+"/sinks.py","rb").read(),globals())'
    payloads['cw'] = payloads['cw'].replace('exec(du, globals())', sink_load)
    payloads = {name: calls.sub(defer, text) for name, text in payloads.items()}
    dispatcher = compact_locals(dispatcher)
    dispatcher += "\n" * (1967 - len(marker.sub(" " * 11, dispatcher).encode()))
    payloads = {name: compact_locals(src) for name, src in payloads.items()}
    # Keep both few-source changes within their existing deferred ranges.
    payloads["cr"] = fit_payload(payloads["cr"], 842)
    payloads["cU"] = fit_payload(payloads["cU"], 444)
    # Keep the many-source and component slices compact. Both are deferred
    # until the many-source route needs them.
    many = payloads['cw']
    many = re.sub(r'(?m)^( +)(if [^:\n]+:|else:)\n +([^\n:]+)\n(?=\1\S)',
                  r'\1\2\3\n', many)
    payloads['cw'] = fit_payload(many.lstrip('\n'), 755)
    payloads['co'] = fit_payload(payloads['co'], 667)
    # The readable solver lives in tools/, but the runtime loader lives at
    # the entry root. Keep the component range offsets recorded by C35.
    component_loader = payloads['scS'].replace('__file__.rsplit("/", 2)', '__file__.rsplit("/", 1)')
    payloads['scS'] = fit_payload(component_loader, 291)
    # Keep the reserved sizes of the broad and weighted-tail payloads.
    payloads['cl'] = fit_payload(payloads['cl'], 447)
    payloads['cu'] = fit_payload(payloads['cu'], 938)
    bulk = payloads['cm'].lstrip('\n')
    bulk = bulk.replace('any(map(list.append, map(d.__getitem__, U), U))',
                        'any(map(list.append,map(d.__getitem__,U),U))')
    payloads['cm'] = bulk + '\n' * (976 - len(marker.sub(' ' * 11, bulk).encode()))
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
    return front, heavy, compact_locals(sinks), more, many_buckets

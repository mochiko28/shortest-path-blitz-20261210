from sys import byteorder
from _heapq import heappop, heappush


def compact_queries(data, n, q):
 end = len(data)
 limit = max(0, end - 16*q)
 remaining = q
 edge_end = None
 carry = []
 groups = {}
 shift = (n - 1).bit_length()
 whitespace = b" \t\n\r\v\f"
 while remaining and end > limit:
  start = max(limit, end - 8192)
  if start > limit:
   newline = data.rfind(b"\n", max(limit, start - 512), start)
   if newline >= 0:
    start = newline + 1
   else:
    while start > limit and data[start-1] not in whitespace:
     start -= 1
  needed = 2*remaining - len(carry)
  fields = data[start:end].rsplit(None, needed)
  if len(fields) > needed:
   edge_end = start + len(fields.pop(0))
  fields.extend(carry)
  carry = [fields.pop(0)] if len(fields) & 1 else []
  remaining -= len(fields) // 2
  pairs = iter(fields)
  for index, (source, target) in enumerate(zip(pairs, pairs), remaining):
   group = groups.get(source)
   if group is None:
    if len(groups) == 8:
     return
    group = groups[source] = bytearray()
   group += ((index << shift) | int(target)).to_bytes(4, byteorder)
  end = start
 if remaining or edge_end is None:
  return
 if min(map(len, groups.values())) * 5 < 4*n:
  return
 return edge_end, {source: memoryview(group).cast("I") for source, group in groups.items()}


from _json import make_scanner

class NumberScanner:
 strict = True
 object_hook = object_pairs_hook = None
 parse_float = float
 parse_int = int
 parse_constant = staticmethod(int)

scan_numbers = make_scanner(NumberScanner())
commas = bytes.maketrans(b" \n", b",,")

def compact_rows(data, start, end, n, radix):
 empty = ()
 rows = [empty] * n
 carry = []
 whitespace = b" \t\n\r\v\f"
 while start < end:
  stop = min(start + 16384, end)
  if stop < end:
   newline = data.rfind(b"\n", start, stop) + 1
   if newline > start:
    stop = newline
   else:
    while stop < end and data[stop] not in whitespace:
     stop += 1
  chunk = data[start:stop]
  try:
   values, _ = scan_numbers("[" + chunk.strip().translate(commas).decode() + "]", 0)
  except (ValueError, StopIteration):
   values = list(map(int, chunk.split()))
  if carry:
   values[:0] = carry
  carry_count = len(values) % 3
  if carry_count:
   carry = values[-carry_count:]
   del values[-carry_count:]
  else:
   carry = []
  values = iter(values)
  for source, target, weight in zip(values, values, values):
   row = rows[source]
   edge = weight * radix + target - source
   if row is empty:
    rows[source] = edge
   elif type(row) is int:
    rows[source] = (row, edge)
   elif len(row) < 8:
    rows[source] = row + (edge,)
   elif len(row) == 8:
    rows[source] = [*row, edge]
   else:
    row.append(edge)
  start = stop
  del chunk, values
 return rows


def compact_search(data, start, n, q, selection):
 end, groups = selection
 shift = (n - 1).bit_length()
 radix = 1 << shift
 mask = radix - 1
 inf = 10**18 << shift
 rows = compact_rows(data, start, end, n, radix)
 del data
 ans = memoryview(bytearray(b"\xff") * (8*q)).cast("q")
 for source, group in groups.items():
  dist = [inf] * n
  search(rows, int(source), dist, mask)
  for item in group:
   label = dist[item & mask]
   if label != inf:
    ans[item >> shift] = label >> shift
  del dist
  groups[source] = None
 del rows, groups, group
 fmt = b"%d" + b"\n%d" * 1023
 return b"\n".join(fmt[:3*len(row)-1] % tuple(row)
     for i in range(0,q,1024) for row in (ans[i:i+1024],))


def search(rows, source, dist, mask):
 pop, push = heappop, heappush
 row = rows[source]
 if type(row) is int:
  rows[source] = (row,)
 dist[source] = source
 queue = [source]
 while queue:
  key = pop(queue)
  node = key & mask
  if key is not dist[node]:
   continue
  for edge in rows[node]:
   label = key + edge
   target = label & mask
   if label >= dist[target]:
    continue
   dist[target] = label
   row = rows[target]
   while type(row) is int:
    label += row
    target = label & mask
    if label >= dist[target]:
     break
    dist[target] = label
    row = rows[target]
   else:
    if row:
     push(queue, label)

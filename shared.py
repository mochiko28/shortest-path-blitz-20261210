def shared_compact_search(data, start, n, q, selection, hub):
 end, groups = selection
 shift = (n - 1).bit_length()
 radix = 1 << shift
 mask = radix - 1
 inf = 10**18 << shift
 rows = compact_rows(data, start, end, n, radix)
 del data
 hub, suffix = shared_hub(rows, hub, mask, inf) if len(groups) >= 2 else (-1, None)
 ans = memoryview(bytearray(b"\xff") * (8*q)).cast("q")
 for source, group in groups.items():
  dist = [inf] * n
  search(rows, int(source), dist, mask)
  if suffix is not None and dist[hub] != inf:
   offset = dist[hub] - hub
   for item in group:
    target = item & mask
    label = dist[target]
    via_hub = suffix[target] + offset
    if via_hub < label:
     label = via_hub
    if label != inf:
     ans[item >> shift] = label >> shift
   groups[source] = None
   continue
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


def shared_hub(rows, hub, mask, inf):
 # In the cut graph, the shortest distance to the hub is preserved.
 # One search from the hub supplies a suffix for every query source.
 if type(rows[hub]) is not list or len(rows[hub]) < 128:
  return -1, None
 suffix = [inf] * len(rows)
 search(rows, hub, suffix, mask)
 rows[hub] = ()
 return hub, suffix

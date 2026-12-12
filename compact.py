from _heapq import heappop, heappush


def compact_queries(data, n, q):
    # Read pairs backward in bounded blocks. The source of a pair can be in
    # the previous block, so carry its target along with the next token batch.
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
                group = groups[source] = [memoryview(bytearray(4*q)).cast("I"), 0]
            group[0][group[1]] = (index << shift) | int(target)
            group[1] += 1
        end = start
    if remaining or edge_end is None:
        return
    if min(group[1] for group in groups.values()) * 5 < n:
        return
    return edge_end, {source: group[:count] for source, (group, count) in groups.items()}


def compact_rows(data, start, end, n, radix):
    empty = ()
    rows = [empty] * n
    carry = []
    whitespace = b" \t\n\r\v\f"
    while start < end:
        stop = min(start + 12288, end)
        if stop < end:
            newline = data.rfind(b"\n", start, stop) + 1
            if newline > start:
                stop = newline
            else:
                while stop < end and data[stop] not in whitespace:
                    stop += 1
        fields = data[start:stop].split()
        if carry:
            fields[:0] = carry
        carry_count = len(fields) % 3
        if carry_count:
            carry = fields[-carry_count:]
            del fields[-carry_count:]
        else:
            carry = []
        values = map(int, fields)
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
    chunks = [fmt % tuple(ans[i:i+1024]) for i in range(0, q-q%1024, 1024)]
    if q % 1024:
        chunks.append(fmt[:3*(q%1024)-1] % tuple(ans[-(q%1024):]))
    return b"\n".join(chunks)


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
            while label < dist[target]:
                dist[target] = label
                row = rows[target]
                if type(row) is not int:
                    if row:
                        push(queue, label)
                    break
                label += row
                target = label & mask

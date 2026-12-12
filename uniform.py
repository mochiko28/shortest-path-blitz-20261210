def uniform_rows(n, m, data, start, end, weight, queries):
    rows = [[] for _ in range(n)]
    remaining = m * 3
    while remaining:
        stop = min(start + 16384, end)
        if stop < end:
            stop = data.rfind(b"\n", start, stop) + 1
            if stop <= start:
                return
        tokens = data[start:stop].split()
        take = min(len(tokens), remaining)
        if take % 3:
            return
        weights = tokens[2:take:3]
        if weights.count(weight) != len(weights):
            return
        if take == remaining and queries is None:
            queries = tokens[take:]
            if stop < end:
                queries.extend(data[stop:end].split())
        del tokens[take:]
        del tokens[2::3]
        values = map(int, tokens)
        any(map(list.append, map(rows.__getitem__, values), values))
        remaining -= take
        start = stop
        if start == end and remaining:
            return
    return rows, queries

from _json import make_scanner


class NumberScanner:
    strict = True
    object_hook = object_pairs_hook = None
    parse_float = float
    parse_int = int
    parse_constant = staticmethod(int)


scan_numbers = make_scanner(NumberScanner())
commas = bytes.maketrans(b" \n", b",,")


def edge_blocks(data, start, count):
    end = len(data)
    carry = []
    while count:
        stop = min(start + 16384, end)
        if stop < end:
            newline = data.rfind(b"\n", start, stop) + 1
            if newline > start:
                stop = newline
            else:
                while stop < end and data[stop] not in b" \t\n\r\v\f":
                    stop += 1
        chunk = data[start:stop]
        try:
            values, _ = scan_numbers("[" + chunk.strip().translate(commas).decode() + "]", 0)
        except (ValueError, StopIteration):
            values = list(map(int, chunk.split()))
        if carry:
            values[:0] = carry
        take = min(count, len(values) - len(values) % 3)
        remaining = values[take:]
        del values[take:]
        yield values
        count -= take
        start = stop
        if not count:
            yield remaining
            yield from query_blocks(data, start, end)
            return
        carry = remaining


def query_blocks(data, start, end):
    while start < end:
        stop = min(start + 32768, end)
        if stop < end:
            newline = data.rfind(b"\n", start, stop) + 1
            if newline > start:
                stop = newline
            else:
                while stop < end and data[stop] not in b" \t\n\r\v\f":
                    stop += 1
        yield map(int, data[start:stop].split())
        start = stop


from itertools import chain


def fan(data, start, n, m, q):
    # The first hub supplies fixed distances to its consecutive leaf layer.
    # Every other edge must enter the upper layer and respect numeric order.
    blocks = edge_blocks(data, start, 3*m)
    weight_limit = 10**18
    first = [weight_limit] * n
    second = first.copy()
    first[0] = second[1] = 0
    left = 2
    remaining = m
    for values in blocks:
        remaining -= len(values) // 3
        tails = values[::3]
        count = tails.count(0)
        if count:
            if tails[:count] != [0] * count or values[1:3*count:3] != list(range(left, left + count)):
                return
            first[left:left + count] = values[2:3*count:3]
            left += count
        if count != len(tails):
            pending = values[3*count:]
            break
        if not remaining:
            return
    upper = [[] for _ in range(n-left)]
    while True:
        items = iter(pending)
        for s, t, w in zip(items, items, items):
            if not left <= t or not 0 < s < t:
                return
            if s == 1:
                if w < second[t]:
                    second[t] = w
            elif s < left:
                candidate = first[s] + w
                if candidate < first[t]:
                    first[t] = candidate
            else:
                upper[s-left].append((t, w))
        if not remaining:
            break
        pending = next(blocks)
        remaining -= len(pending) // 3
    for s, row in enumerate(upper, left):
        a, b = first[s], second[s]
        for t, w in row:
            if (candidate := a + w) < first[t]:
                first[t] = candidate
            if (candidate := b + w) < second[t]:
                second[t] = candidate
    numbers = chain.from_iterable(blocks)
    labels = first, second
    try:
        answer = [-1 if (key := labels[s][t]) == weight_limit else key
                  for s, t in zip(numbers, numbers)]
    except IndexError:
        return
    if len(answer) == q:
        return (b"%d" + b"\n%d" * (q - 1)) % tuple(answer)


def family(b, start, n, m, q):
    return fan(b, start, n, m, q)

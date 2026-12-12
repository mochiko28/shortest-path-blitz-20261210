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


from itertools import accumulate, chain


def chain_walk(data, start, n, m, q):
    blocks = edge_blocks(data, start, 3*m)
    prefix = [0]
    remaining = m
    for values in blocks:
        count = len(values) // 3
        remaining -= count
        begin = len(prefix) - 1
        take = min(count, n - 1 - begin)
        if take:
            stop = begin + take
            if (values[:3*take:3] != list(range(begin, stop))
                    or values[1:3*take:3] != list(range(begin + 1, stop + 1))):
                return
            prefix.extend(accumulate(values[2:3*take:3], initial=prefix[-1]))
            del prefix[begin]
        edges = iter(values[3*take:])
        for s, t, w in zip(edges, edges, edges):
            if s < t and w < prefix[t] - prefix[s]:
                return
        if not remaining:
            break
    if len(prefix) != n:
        return
    numbers = chain.from_iterable(blocks)
    answer = []
    for s, t in zip(numbers, numbers):
        if s > t:
            return
        answer.append(prefix[t] - prefix[s])
    if len(answer) == q:
        return (b"%d" + b"\n%d" * (q - 1)) % tuple(answer)


def family(b, start, n, m, q):
    return chain_walk(b, start, n, m, q)

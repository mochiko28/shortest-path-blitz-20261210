import gc
import posix
import sys
from itertools import islice

if __name__ != "__main__":
    from _heapq import heapify, heappop, heappush


NODE_BITS = 15
NODE_MASK = (1 << NODE_BITS) - 1
# A tentative path has at most N edges, each weighing at most 10**12.
WINDOW = 10**18 << NODE_BITS


def build_graph(n, m, values, uniform):
    graph = [[] for _ in range(n)]
    edges = islice(values, 3 * m)
    if uniform:
        for source, target, _ in zip(edges, edges, edges):
            graph[source].append(target)
    else:
        for source, target, weight in zip(edges, edges, edges):
            graph[source].append((weight << NODE_BITS) | target)
        for source, outgoing in enumerate(graph):
            if len(outgoing) >= 64:
                best = {}
                for edge in outgoing:
                    target = edge & NODE_MASK
                    if target != source and edge < best.get(target, WINDOW):
                        best[target] = edge
                graph[source] = list(best.values())
    return graph


def closed_exits(graph):
    exits = [WINDOW] * len(graph)
    for source, outgoing in enumerate(graph):
        neighbor = -1
        best = WINDOW
        for edge in outgoing:
            target = edge & NODE_MASK
            if target == source:
                continue
            if neighbor != -1 and neighbor != target:
                return None
            neighbor = target
            if edge < best:
                best = edge
        exits[source] = best

    # Each exit must end at a sink or lead straight back to the source.
    for source, edge in enumerate(exits):
        if edge != WINDOW:
            onward = exits[edge & NODE_MASK]
            if onward != WINDOW and (onward & NODE_MASK) != source:
                return None
    return exits


def answer_closed_exits(exits, sources, destinations):
    answers = []
    for source, target in zip(sources, destinations):
        edge = exits[source]
        if source == target:
            answers.append(0)
        elif edge != WINDOW and (edge & NODE_MASK) == target:
            answers.append(edge >> NODE_BITS)
        else:
            answers.append(-1)
    return answers


def search_uniform(graph, source, pending, dist, offset, weight):
    dist[source] = offset
    if not pending or not graph[source]:
        return

    old_label = offset + WINDOW
    if weight == 0:
        stack = [source]
        while stack and pending:
            node = stack.pop()
            pending.discard(node)
            if not pending:
                break
            for target in graph[node]:
                if dist[target] >= old_label:
                    dist[target] = offset
                    stack.append(target)
    else:
        level = [source]
        next_distance = offset + weight
        while level and pending:
            next_level = []
            for node in level:
                pending.discard(node)
                if not pending:
                    break
                for target in graph[node]:
                    if dist[target] >= old_label:
                        dist[target] = next_distance
                        next_level.append(target)
            level = next_level
            next_distance += weight


def search_heap(graph, source, pending, dist, offset, wanted):
    mask = NODE_MASK
    first = offset + source
    dist[source] = first
    if not pending or not graph[source]:
        return

    stamp = source + 1
    remaining = len(pending)
    for target in pending:
        wanted[target] = stamp

    outgoing = graph[source]
    if len(outgoing) >= 64:
        # These destinations are distinct and the source has no self-loop.
        heap = [offset + edge for edge in outgoing] if offset else outgoing.copy()
        for key in heap:
            dist[key & mask] = key
        heapify(heap)
    else:
        heap = [first]

    while heap:
        key = heappop(heap)
        node = key & mask
        if key != dist[node]:
            continue
        if wanted[node] == stamp:
            remaining -= 1
            if not remaining:
                break
        distance = key - node
        for edge in graph[node]:
            target = edge & mask
            candidate = distance + edge
            if candidate < dist[target]:
                dist[target] = candidate
                heappush(heap, candidate)


def search_leaf_heap(graph, source, pending, dist):
    leaves = {target for target in pending if not graph[target]}
    pending.difference_update(leaves)
    dist[source] = source
    heap = []
    for key in graph[source]:
        target = key & NODE_MASK
        dist[target] = key
        if graph[target]:
            heap.append(key)
    heapify(heap)

    leaf_bound = None
    while heap:
        if not pending and leaf_bound is None:
            leaf_bound = max((dist[target] >> NODE_BITS for target in leaves), default=0)
        key = heappop(heap)
        if leaf_bound is not None and key >> NODE_BITS >= leaf_bound:
            break
        node = key & NODE_MASK
        if key != dist[node]:
            continue
        pending.discard(node)
        if not pending and not leaves:
            break
        distance = key ^ node
        for edge in graph[node]:
            target = edge & NODE_MASK
            candidate = distance + edge
            if candidate < dist[target]:
                dist[target] = candidate
                if graph[target]:
                    heappush(heap, candidate)


def sources_are_nearby(graph, groups, root):
    remaining = set(groups)
    remaining.remove(root)
    seen = {root}
    queue = [root]
    budget = 32
    for node in queue:
        for edge in graph[node]:
            if not budget:
                return False
            budget -= 1
            target = edge & NODE_MASK
            if target not in seen:
                seen.add(target)
                remaining.discard(target)
                if not remaining:
                    return True
                queue.append(target)
    return False


def shared_labels(graph, root, source_bits):
    dist = [WINDOW] * len(graph)
    ancestors = [0] * len(graph)
    dist[root] = root
    heap = [root]
    while heap:
        key = heappop(heap)
        node = key & NODE_MASK
        if key != dist[node]:
            continue
        distance = key ^ node
        mask = ancestors[node] | source_bits.get(node, 0)
        ancestors[node] = mask
        for edge in graph[node]:
            target = edge & NODE_MASK
            candidate = distance + edge
            if candidate < dist[target]:
                dist[target] = candidate
                ancestors[target] = mask
                heappush(heap, candidate)
    return dist, ancestors


def forward_labels(graph, groups):
    # Increasing edges let us settle labels in vertex order.
    for source in range(len(graph) - 1, -1, -1):
        for edge in graph[source]:
            if (edge & NODE_MASK) <= source:
                return None

    labels = {}
    for source, targets in groups.items():
        dist = labels[source] = [WINDOW] * len(graph)
        dist[source] = source
        for node in range(source, max(targets, default=source)):
            key = dist[node]
            if key != WINDOW:
                distance = key ^ node
                for edge in graph[node]:
                    target = edge & NODE_MASK
                    candidate = distance + edge
                    if candidate < dist[target]:
                        dist[target] = candidate
    return labels


def dense_heap_labels(graph, groups):
    wide = max(64, len(graph) // 4)
    for source in groups:
        if len(graph[source]) >= wide:
            labels = forward_labels(graph, groups)
            if labels is not None:
                return labels
            break
    labels = {}
    wanted = [0] * len(graph)
    if 2 <= len(groups) <= 8 and all(len(targets) >= 128 for targets in groups.values()):
        root = min(groups)
        if sources_are_nearby(graph, groups, root):
            bits = {source: 1 << i for i, source in enumerate(groups) if source != root}
            root_dist, ancestors = shared_labels(graph, root, bits)
            labels[root] = root_dist
            del groups[root]
            for source, targets in groups.items():
                dist = [WINDOW] * len(graph)
                bit = bits[source]
                certified = {target for target in targets if ancestors[target] & bit}
                search_heap(graph, source, targets - certified, dist, 0, wanted)
                # A suffix of a shortest path is itself shortest.
                offset = root_dist[source] & ~NODE_MASK
                for target in certified:
                    dist[target] = root_dist[target] - offset
                labels[source] = dist
            return labels

    for source, targets in groups.items():
        dist = labels[source] = [WINDOW] * len(graph)
        outgoing = graph[source]
        if (targets and len(groups) == 1 and len(outgoing) >= wide
                and sum(not graph[edge & NODE_MASK] for edge in outgoing) * 2 >= len(outgoing)):
            search_leaf_heap(graph, source, targets, dist)
        else:
            search_heap(graph, source, targets, dist, 0, wanted)
    return labels


def answer_queries(graph, sources, destinations, distinct_sources, weight):
    shift = NODE_BITS if weight is None else 0
    if len(distinct_sources) <= 8:
        if len(distinct_sources) == 1:
            source = next(iter(distinct_sources))
            targets = set(destinations)
            targets.discard(source)
            groups = {source: targets}
        else:
            groups = {source: set() for source in distinct_sources}
            for source, target in zip(sources, destinations):
                if source != target:
                    groups[source].add(target)

        if weight is None:
            labels = dense_heap_labels(graph, groups)
        else:
            labels = {}
            for source, targets in groups.items():
                dist = labels[source] = [WINDOW] * len(graph)
                search_uniform(graph, source, targets, dist, 0, weight)
        if len(labels) == 1:
            dist = next(iter(labels.values()))
            return [-1 if dist[target] == WINDOW else dist[target] >> shift
                    for target in destinations]
        return [-1 if labels[source][target] == WINDOW else labels[source][target] >> shift
                for source, target in zip(sources, destinations)]

    answers = [-1] * len(sources)
    groups = {}
    for index, (source, target) in enumerate(zip(sources, destinations)):
        if source == target:
            answers[index] = 0
        elif graph[source]:
            targets = groups.get(source)
            if targets is None:
                targets = groups[source] = {}
            indices = targets.get(target)
            if indices is None:
                targets[target] = [index]
            else:
                indices.append(index)

    dist = [WINDOW] * len(graph)
    wanted = [0] * len(graph) if weight is None else None
    offset = 0
    for source, targets in groups.items():
        # Labels from earlier searches lie above the current distance window.
        offset -= WINDOW
        if weight is None:
            search_heap(graph, source, targets, dist, offset, wanted)
        else:
            search_uniform(graph, source, set(targets), dist, offset, weight)
        old_label = offset + WINDOW
        for target, indices in targets.items():
            value = dist[target]
            if value < old_label:
                distance = (value - offset) >> shift
                for index in indices:
                    answers[index] = distance
    return answers


def solve_graph(graph, q, sources, destinations, weight):
    distinct_sources = set(sources)
    if weight is None and q >= 1024 and len(distinct_sources) * 4 >= len(graph):
        exits = closed_exits(graph)
        if exits is not None:
            return answer_closed_exits(exits, sources, destinations)
    return answer_queries(graph, sources, destinations, distinct_sources, weight)


def write_output(path, data):
    fd = posix.open(path, posix.O_WRONLY | posix.O_CREAT | posix.O_TRUNC, 0o666)
    written = posix.write(fd, data)
    if written < len(data):
        remaining = memoryview(data)[written:]
        while remaining:
            remaining = remaining[posix.write(fd, remaining):]
    posix.close(fd)


def main():
    global heapify, heappop, heappush

    if len(sys.argv) > 1:
        input_path, output_path = sys.argv[1:]
    else:
        name, = posix.listdir("/input")
        input_path = "/input/" + name
        output_path = "/output/" + name[:-3] + ".out"

    with open(input_path, "rb") as input_file:
        n, m, q = map(int, input_file.readline().split())
        raw = input_file.read()
    if not m:
        values = iter(raw.split())
        data = b"".join(b"0\n" if s == t else b"-1\n" for s, t in zip(values, values))
        write_output(output_path, data)
        posix._exit(0)

    lines = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and len(set(raw[-780:].rsplit(b"\n", 65)[1:-1])) <= 32:
        lines = raw.rsplit(b"\n", q + 1)
        raw = lines.pop(0)
        lines.pop()
        unique = dict.fromkeys(lines)

    tokens = raw.split()
    if lines is not None:
        tokens.extend(b" ".join(unique).split())
    del raw
    first_query = 3 * m
    source = tokens[first_query]
    if (source == tokens[first_query + 1]
            and tokens[first_query::2] == tokens[first_query + 1::2]):
        write_output(output_path, b"0\n" * q)
        posix._exit(0)

    from _heapq import heapify, heappop, heappush

    sources = None
    if (q >= 8192 and lines is None and source == tokens[-2]
            and tokens[first_query::2].count(source) == q):
        sources = [int(source)] * q
        destinations = list(map(int, tokens[first_query + 1::2]))

    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    weights = tokens[2:first_query:3]
    weight = int(weights[0]) if weights.count(weights[0]) == m else None
    values = map(int, tokens)
    del weights, tokens
    graph = build_graph(n, m, values, weight is not None)
    if sources is None:
        queries = list(values)
        sources = queries[::2]
        destinations = queries[1::2]
    answers = solve_graph(graph, q, sources, destinations, weight)
    output = map(str, answers)
    if lines is not None:
        rendered = dict(zip(unique, output))
        output = map(rendered.__getitem__, lines)
    write_output(output_path, "\n".join(output).encode())
    posix._exit(0)


if __name__ == "__main__":
    gc.disable()
    main()

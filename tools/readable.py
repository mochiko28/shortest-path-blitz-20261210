import posix
import sys

_HEAP_SEED_SOURCE = '''
def seed_row(outgoing, source):
    best = {}
    for edge in outgoing:
        target = edge & NODE_MASK
        if target != source and edge < best.get(target, WINDOW):
            best[target] = edge
    return best.values()


def seed_heap(outgoing, source, offset, dist, wide):
    mask = NODE_MASK
    if not offset and len(outgoing) >= wide:
        # A fresh distance array can record the best seed for each target.
        unseen = WINDOW
        seeded = []
        for key in outgoing:
            target = key & mask
            previous = dist[target]
            if key < previous:
                if previous is unseen:
                    seeded.append(target)
                dist[target] = key
        heap = [dist[target] for target in seeded]
    else:
        heap = [offset + edge for edge in seed_row(outgoing, source)]
        for key in heap:
            dist[key & mask] = key
    heapify(heap)
    return heap
'''


_BULK_GRAPH_SOURCE = '''
def build_graph(n, edges, uniform, compact_weights):
    graph = [[] for _ in range(n)]
    if uniform:
        any(map(list.append, map(graph.__getitem__, edges), edges))
    elif compact_weights:
        radix = 1 << NODE_BITS
        for source, target, weight in zip(edges, edges, edges):
            graph[source].append(weight * radix + target)
    else:
        for source, target, weight in zip(edges, edges, edges):
            graph[source].append((weight << NODE_BITS) | target)
    return graph


def build_bulk_graph(n, m, tokens, first_query):
    global heapify, heappop, heappush
    # Byte equality certifies a uniform weight. Other spellings can use the heap.
    first_weight = tokens[2]
    weight = None
    if first_weight == tokens[3 * (m // 2) + 2] == tokens[first_query - 1]:
        weights = tokens[2:first_query:3]
        if weights.count(first_weight) == m:
            weight = int(first_weight)
        del weights
    if weight is not None:
        exec(_UNIFORM_SOURCE, globals())
    else:
        from _heapq import heapify, heappop, heappush
    light = False
    if weight is None and m >= 1024:
        sample = tokens[2:first_query:3 * (m // 16)]
        light = len(sample) - sample.count(b"0") - sample.count(b"1") - sample.count(b"2") <= 1
    route = int(light)
    if (weight is None and not light and 3 * n <= m <= 5 * n
            and max(map(len, tokens[2:first_query:3 * max(1, m // 24)])) <= 5):
        route = 2
    compact_weights = len(first_weight) <= 9 and len(tokens[first_query - 1]) <= 9
    if weight is not None:
        del tokens[2:first_query:3]
    graph = build_graph(n, map(int, tokens), weight is not None, compact_weights)
    return graph, weight, route
'''


_CLOSED_EXITS_SOURCE = '''
def closed_exits(graph):
    unseen = WINDOW
    mask = NODE_MASK
    exits = [unseen] * len(graph)
    for source, outgoing in enumerate(graph):
        neighbor = -1
        best = unseen
        for edge in outgoing:
            target = edge & mask
            if target == source:
                continue
            if target != neighbor:
                if neighbor != -1:
                    return None
                neighbor = target
            if edge < best:
                best = edge
        exits[source] = best

    # Each exit must end at a sink or lead straight back to the source.
    for source, edge in enumerate(exits):
        if edge != unseen:
            onward = exits[edge & mask]
            if onward != unseen and (onward & mask) != source:
                return None
    return exits


def answer_closed_exits(exits, sources, destinations):
    unseen = WINDOW
    mask = NODE_MASK
    bits = NODE_BITS
    return [0 if source == target else
            edge >> bits if (edge := exits[source]) != unseen and edge & mask == target else -1
            for source, target in zip(sources, destinations)]

'''


_UNIFORM_SOURCE = '''
def search_uniform(graph, source, pending, dist, offset, weight):
    dist[source] = offset
    if not pending or not graph[source]:
        return

    old_label = offset + WINDOW
    if weight == 0:
        stack = [source]
        while stack:
            node = stack.pop()
            pending.discard(node)
            if not pending:
                break
            for target in graph[node]:
                if dist[target] >= old_label:
                    dist[target] = offset
                    stack.append(target)
    else:
        if not offset and weight >= 1 << 30 and len(graph) >= 4096:
            # A flat queue avoids allocating a list for each narrow BFS level.
            discovered = [source]
            checked = 0
            check_at = 127
            for index, node in enumerate(discovered):
                next_distance = dist[node] + weight
                for target in graph[node]:
                    if dist[target] >= old_label:
                        dist[target] = next_distance
                        discovered.append(target)
                if index == check_at:
                    pending.difference_update(discovered[checked:])
                    if not pending:
                        return
                    checked = len(discovered)
                    check_at += 128
            return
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


def uniform_labels(graph, groups, weight):
    labels = {}
    n = len(graph)
    if weight >= 1 << 30 and n >= 4096 and len(groups) > 1:
        for source, targets in groups.items():
            row = graph[source]
            if targets and len(row) == 1 and row[0] != source and row[0] in groups:
                successor = row[0]
                # Every path from source to another vertex starts at successor.
                pending = groups[successor] | (targets - {source})
                pending.discard(successor)
                successor_dist = labels[successor] = [WINDOW] * n
                search_uniform(graph, successor, pending, successor_dist, 0, weight)
                dist = labels[source] = [WINDOW] * n
                for target in targets:
                    value = successor_dist[target]
                    if value != WINDOW:
                        dist[target] = weight + value
                dist[source] = 0
                break
    for source, targets in groups.items():
        if source not in labels:
            dist = labels[source] = [WINDOW] * n
            search_uniform(graph, source, targets, dist, 0, weight)
    return labels
'''


_HEAP_SOURCE = '''
seed_heap = None


def search_heap(graph, source, pending, dist, offset, wanted, shortcuts=True):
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
        if seed_heap is None:
            exec(_HEAP_SEED_SOURCE, globals())
        heap = seed_heap(outgoing, source, offset, dist, max(64, len(graph) // 4))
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
                if shortcuts:
                    onward = graph[target]
                    if len(onward) <= 1 and wanted[target] != stamp:
                        # No query requires settling this vertex. Propagate its sole
                        # edge now and let the heap settle the next vertex in order.
                        if not onward:
                            continue
                        following, = onward
                        candidate += following - target
                        target = following & mask
                        if candidate >= dist[target]:
                            continue
                        dist[target] = candidate
                heappush(heap, candidate)
'''


_LEAF_HEAP_SOURCE = '''
def search_leaf_heap(graph, source, pending, dist):
    leaves = {target for target in pending if not graph[target]}
    pending.difference_update(leaves)
    dist[source] = source
    heap = []
    mask = NODE_MASK
    outgoing = graph[source]
    if len(outgoing) >= len(graph) // 2:
        unseen = WINDOW
        for key in outgoing:
            target = key & mask
            if key < dist[target]:
                dist[target] = key
        for target, row in enumerate(graph):
            if not row or target == source or dist[target] == unseen:
                continue
            # A return to the source cannot improve any label.
            for edge in row:
                if (edge & mask) != source:
                    heap.append(dist[target])
                    break
    else:
        exec(_HEAP_SEED_SOURCE, globals())
        for key in seed_row(outgoing, source):
            target = key & mask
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
'''




_NATURAL_CHAIN_SOURCE = '''
def chain_labels(graph):
    # A nondecreasing prefix is a shortest-path potential if every arc
    # respects it and every consecutive step has a tight edge.
    dist = [WINDOW] * len(graph)
    bounds = dist.copy()
    mask = NODE_MASK
    distance = 0
    for node, outgoing in enumerate(graph):
        key = distance + node
        if key > bounds[node]:
            return None
        dist[node] = key
        next_key = WINDOW
        successor = node + 1
        for edge in outgoing:
            target = edge & mask
            if target == successor:
                if edge < next_key:
                    next_key = edge
            elif target > successor:
                candidate = distance + edge
                if candidate < bounds[target]:
                    bounds[target] = candidate
        if next_key == WINDOW and successor < len(graph):
            return None
        distance += next_key - successor
    return dist


'''


_SHARED_SOURCE = '''
def answer_shared(graph, groups, root, labels, wanted):
    bits = {source: 1 << i for i, source in enumerate(groups) if source != root}
    chain = None
    if root == 0 and len(graph[0]) < 16 and any(edge & NODE_MASK == 1 for edge in graph[0]):
        exec(_NATURAL_CHAIN_SOURCE, globals())
        chain = chain_labels(graph)
    if chain is None:
        exec(_SHARED_HEAP_SOURCE, globals())
        root_dist, ancestors = shared_labels(graph, root, bits)
    else:
        root_dist = chain
    labels[root] = root_dist
    del groups[root]
    for source, targets in groups.items():
        dist = [WINDOW] * len(graph)
        bit = bits[source]
        if chain is None:
            certified = {target for target in targets if ancestors[target] & bit}
        else:
            certified = {target for target in targets if target >= source}
        search_heap(graph, source, targets - certified, dist, 0, wanted)
        # A suffix of a shortest path is itself shortest.
        offset = root_dist[source] & ~NODE_MASK
        for target in certified:
            dist[target] = root_dist[target] - offset
        labels[source] = dist
    return labels
'''


_SHARED_HEAP_SOURCE = '''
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
'''


_FORWARD_SOURCE = '''
def forward_labels(graph, groups):
    mask = NODE_MASK
    unseen = WINDOW
    # Increasing edges let us settle labels in vertex order.
    for source in range(len(graph) - 1, -1, -1):
        for edge in graph[source]:
            if (edge & mask) <= source:
                return None

    labels = {}
    for source, targets in groups.items():
        dist = labels[source] = [unseen] * len(graph)
        dist[source] = source
        stop = max(targets, default=source)
        if stop <= source or not graph[source]:
            continue
        first = stop
        for edge in graph[source]:
            target = edge & mask
            if edge < dist[target]:
                dist[target] = edge
                if target < first:
                    first = target
        for node in range(first, stop):
            key = dist[node]
            if key != unseen:
                distance = key - node
                for edge in graph[node]:
                    target = edge & mask
                    candidate = distance + edge
                    if candidate < dist[target]:
                        dist[target] = candidate
    return labels
'''


_FORWARD_PREFIX_SOURCE = '''
def forward_prefix_labels(graph, groups):
    mask = NODE_MASK
    unseen = WINDOW
    stop = 1 + max(max(targets, default=source) for source, targets in groups.items())
    # A path that leaves the queried prefix must have an edge back into it
    # to improve any answer. Check this cut once for all sources.
    for node in range(stop, len(graph)):
        for edge in graph[node]:
            if edge & mask < stop:
                return None
    labels = {}
    for source, targets in groups.items():
        dist = labels[source] = [unseen] * len(graph)
        dist[source] = source
        if source >= stop or not targets:
            continue
        first = stop
        for edge in graph[source]:
            target = edge & mask
            if target <= source:
                return None
            if edge < dist[target]:
                dist[target] = edge
                if target < first:
                    first = target
        for node in range(first, stop):
            key = dist[node]
            if key != unseen:
                distance = key - node
                for edge in graph[node]:
                    target = edge & mask
                    if target <= node:
                        return None
                    candidate = distance + edge
                    if candidate < dist[target]:
                        dist[target] = candidate
    return labels

'''


_LIGHT_SOURCE = '''
def _light_weight_labels(graph, groups):
    labels = {}
    bits = NODE_BITS
    mask = NODE_MASK
    root = partner = None
    for source in groups:
        if len(graph[source]) > 32:
            continue
        for edge in graph[source]:
            target = edge & mask
            if (target != source and edge >> bits <= 1 and target in groups
                    and len(graph[target]) <= 32 and source in graph[target]):
                root, partner = source, target
                break
        if partner is not None:
            break
    if partner is not None:
        groups = {root: groups[root], **groups}
    for source, targets in groups.items():
        if source in labels:
            continue
        dist = labels[source] = [WINDOW] * len(graph)
        dist[source] = 0
        remaining = len(targets)
        if not remaining:
            continue
        wanted = [False] * len(graph)
        for target in targets:
            wanted[target] = True
        buckets = ([source], [], [])
        heavy = []
        distance = 0
        # These lists hold the current distance and the next two.
        # Larger jumps enter through the heap when their distance is due.
        while remaining:
            current, soon, later = buckets
            enqueue = (current.append, soon.append, later.append)
            while heavy and heavy[0] >> bits <= distance:
                current.append(heappop(heavy) & mask)
            for node in current:
                if dist[node] != distance:
                    continue
                if wanted[node]:
                    remaining -= 1
                    if not remaining:
                        break
                for edge in graph[node]:
                    target = edge & mask
                    weight = edge >> bits
                    candidate = distance + weight
                    if candidate < dist[target]:
                        dist[target] = candidate
                        try:
                            enqueue[weight](target)
                        except IndexError:
                            heappush(heavy, (candidate << bits) | target)
            current.clear()
            if soon or later:
                buckets = (soon, later, current)
                distance += 1
            elif heavy:
                distance = heavy[0] >> bits
            else:
                break
        # Reuse only after the ordinary root search has exhausted its frontier.
        if source == root and remaining:
            root_dist = labels[root]
            if not root_dist[partner]:
                labels[partner] = root_dist
            else:
                # The direct arcs give d(root, partner) = 1 and d(partner, root) = 0.
                # A partner path improves on the root label iff every edge is tight.
                dist = labels[partner] = root_dist.copy()
                dist[partner] = 0
                reachable = [partner]
                for node in reachable:
                    distance = root_dist[node]
                    for edge in graph[node]:
                        target = edge & mask
                        candidate = distance + (edge >> bits)
                        # A root relaxation cannot beat the certified root
                        # label, so it cannot revisit an already lowered one.
                        if candidate == dist[target]:
                            dist[target] = candidate - 1
                            reachable.append(target)
    return labels
'''


_SPARSE_COMPONENT_SOURCE = '''
def sparse_components(graph, reverse):
    with open(__file__.rsplit("/", 2)[0] + "/components.py", "rb") as source_file:
        exec(source_file.read(), globals())
    return component_labels(graph, reverse, NODE_MASK)
'''


_SPARSE_TARGETS_SOURCE = '''
def bidirectional_distance(graph, reverse, source, target, work, forward_dist, reverse_dist, base):
    limit = min(1024, work[0])
    if limit <= 1:
        return None
    bits = NODE_BITS
    mask = NODE_MASK
    pop = heappop
    push = heappush
    # Previous pairs left labels at or above this pair's exclusive limit.
    limit_label = base + WINDOW
    forward_dist[source] = seed_source = base + source
    reverse_dist[target] = seed_target = base + target
    forward = [seed_source]
    backward = [seed_target]
    twice = base + base
    best = twice + WINDOW
    budget = limit
    while forward and backward:
        # A sum of packed keys can only overestimate the distance sum.
        left, right = forward[0], backward[0]
        if left + right >= best and (left >> bits) + (right >> bits) >= best >> bits:
            break
        if len(forward) <= len(backward):
            heap, dist, other, rows = forward, forward_dist, reverse_dist, graph
        else:
            heap, dist, other, rows = backward, reverse_dist, forward_dist, reverse
        key = pop(heap)
        node = key & mask
        if key is not dist[node]:
            continue
        budget -= 1
        if not budget:
            return None
        distance = key - node
        for edge in rows[node]:
            neighbor = edge & mask
            candidate = distance + edge
            if candidate < dist[neighbor]:
                dist[neighbor] = candidate
                push(heap, candidate)
                opposite = other[neighbor]
                if opposite < limit_label:
                    joined = candidate + opposite - 2 * neighbor
                    if joined < best:
                        best = joined
    work[0] -= limit - budget
    return best - twice


def sparse_target_labels(graph, groups):
    # Nearby targets often settle before building a reverse graph would pay off.
    nonlocal_pairs = 0
    for source, targets in groups.items():
        neighbors = {edge & NODE_MASK for edge in graph[source]}
        nonlocal_pairs += len(targets - neighbors)
    if nonlocal_pairs < 8:
        return None

    mask = NODE_MASK
    reverse = [[] for _ in graph]
    for source, row in enumerate(graph):
        for edge in row:
            target = edge & mask
            reverse[target].append(edge - target + source)

    # Reverse exploration is outside the forward reach bound. Cap total
    # settlements per source using the largest row on either side.
    width = max(max(map(len, graph)), max(map(len, reverse)))
    budget = 65536 // (1 + width)
    if budget <= 1:
        return None
    labels = {}
    wanted = [0] * len(graph)
    component = None
    heap_loaded = False
    # Decreasing packed offsets let both directions share labels across pairs.
    # WINDOW exceeds the maximum supported path weight after packing.
    base = WINDOW * sum(map(len, groups.values()))
    forward_dist = [base] * len(graph)
    reverse_dist = forward_dist.copy()
    for source, targets in groups.items():
        dist = labels[source] = [WINDOW] * len(graph)
        dist[source] = source
        if component is not None:
            targets = {target for target in targets if component[target] == component[source]}
        work = [budget]
        for target in targets:
            base -= WINDOW
            value = bidirectional_distance(graph, reverse, source, target, work, forward_dist, reverse_dist, base)
            if value is None:
                if component is None:
                    exec(_SPARSE_COMPONENT_SOURCE, globals())
                    component = sparse_components(graph, reverse)
                    targets = {target for target in targets if component[target] == component[source]}
                if not heap_loaded:
                    exec(_HEAP_SOURCE, globals())
                    heap_loaded = True
                dist = labels[source] = [WINDOW] * len(graph)
                search_heap(graph, source, targets, dist, 0, wanted)
                break
            if value != WINDOW:
                dist[target] = value + target
    return labels
'''


_DISTANCE_BLOCK_SOURCE = '''
from _signal import ITIMER_VIRTUAL, SIGVTALRM, SIG_IGN, setitimer, signal


class BlockSearchExpired(Exception):
    pass


block_timer_active = False


def expire_block_search(signum, frame):
    if block_timer_active:
        raise BlockSearchExpired


def distance_block_labels(graph, groups):
    global block_timer_active
    if block_timer_active:
        return blocked_labels(graph, groups)
    signal(SIGVTALRM, expire_block_search)
    try:
        try:
            block_timer_active = True
            # Allow for slower CPUs and coarse CPU accounting.
            setitimer(ITIMER_VIRTUAL, 0.100)
            return blocked_labels(graph, groups)
        finally:
            block_timer_active = False
            setitimer(ITIMER_VIRTUAL, 0)
            # Disarming stops the timer. Ignoring its signal clears any
            # pending delivery for this dedicated process.
            signal(SIGVTALRM, SIG_IGN)
    except BlockSearchExpired:
        # An expiry at the start of cleanup can interrupt the disarm.
        block_timer_active = False
        setitimer(ITIMER_VIRTUAL, 0)
        signal(SIGVTALRM, SIG_IGN)
    exec(_HEAP_SOURCE, globals())
    labels = {}
    wanted = [0] * len(graph)
    for source, targets in groups.items():
        dist = labels[source] = [WINDOW] * len(graph)
        search_heap(graph, source, targets, dist, 0, wanted)
    return labels


def blocked_labels(graph, groups):
    labels = {}
    # Drain every improvement in a 128-distance block before advancing.
    shift = NODE_BITS + 7
    mask = NODE_MASK
    ceiling = 1 << (NODE_BITS + 17)
    heap_loaded = False
    for source, targets in groups.items():
        dist = labels[source] = [ceiling] * len(graph)
        dist[source] = source
        if not targets:
            continue
        buckets = [[] for _ in range(1024)]
        buckets[0].append(source)
        if 8 * len(targets) >= len(graph):
            # A broad batch benefits from draining the bounded frontier
            # without target bookkeeping on each settled label.
            for row in buckets:
                for key in row:
                    node = key & mask
                    if key is not dist[node]:
                        continue
                    distance = key - node
                    for edge in graph[node]:
                        target = edge & mask
                        candidate = distance + edge
                        if candidate < dist[target]:
                            dist[target] = candidate
                            buckets[candidate >> shift].append(candidate)
            remaining = max(map(dist.__getitem__, targets)) == ceiling
        else:
            pending = [False] * len(graph)
            for target in targets:
                pending[target] = True
            remaining = len(targets)
            for row in buckets:
                for key in row:
                    node = key & mask
                    if key is not dist[node]:
                        continue
                    if pending[node]:
                        pending[node] = False
                        remaining -= 1
                    distance = key - node
                    for edge in graph[node]:
                        target = edge & mask
                        candidate = distance + edge
                        if candidate < dist[target]:
                            dist[target] = candidate
                            buckets[candidate >> shift].append(candidate)
                if not remaining:
                    break
        # Paths leaving the bounded range cannot improve a label inside it.
        # Restart only if some queried targets could still need those paths.
        if remaining:
            if not heap_loaded:
                exec(_HEAP_SOURCE, globals())
                heap_loaded = True
            dist = labels[source] = [WINDOW] * len(graph)
            search_heap(graph, source, targets, dist, 0, [0] * len(graph))
    return labels
'''


_BROAD_SOURCE = '''
def search_broad(graph, source, dist):
    mask = NODE_MASK
    pop = heappop
    push = heappush
    if len(graph) >= 10000 and 0 < max(graph[source], default=0) < 1 << (NODE_BITS + 11):
        if 'try_broad_blocks' not in globals():
            exec(_ROAD_BROAD_SOURCE, globals())
        if try_broad_blocks(graph, source, dist):
            return
    dist[source] = source
    heap = [source]
    while heap:
        key = pop(heap)
        node = key & mask
        if key is not dist[node]:
            continue
        distance = key - node
        for edge in graph[node]:
            target = edge & mask
            candidate = distance + edge
            if candidate < dist[target]:
                dist[target] = candidate
                row = graph[target]
                # A vertex with one exit needs no heap entry once its
                # improved distance has been propagated down that edge.
                if len(row) == 1:
                    following, = row
                    candidate += following - target
                    target = following & mask
                    if candidate >= dist[target]: continue
                    dist[target] = candidate
                    row = graph[target]
                if row: push(heap, candidate)
'''


_ORDERED_CHAIN_SOURCE = '''
def ordered_chain_labels(graph, groups, root, direction):
    n = len(graph)
    start = root if direction == 1 else n - 1 - root
    order = list(range(n))
    if direction == -1:
        order.reverse()
    order = order[start:] + order[:start]
    ranks = list(range(n - start, n)) + list(range(n - start))
    if direction == -1:
        ranks.reverse()
    dist = [WINDOW] * n
    bounds = dist.copy()
    mask = NODE_MASK
    distance = 0
    for rank, node in enumerate(order):
        key = distance + node
        if key > bounds[node]:
            return None
        dist[node] = key
        successor_rank = rank + 1
        if successor_rank == n:
            break
        next_key = WINDOW
        for edge in graph[node]:
            target = edge & mask
            target_rank = ranks[target]
            if target_rank == successor_rank:
                if edge < next_key:
                    next_key = edge
            elif target_rank > successor_rank:
                candidate = distance + edge
                if candidate < bounds[target]:
                    bounds[target] = candidate
        if next_key == WINDOW:
            return None
        distance += next_key - order[successor_rank]

    labels = {root: dist}
    heap_loaded = False
    for source, targets in groups.items():
        if source == root:
            continue
        source_rank = ranks[source]
        prefix = {target for target in targets if ranks[target] < source_rank}
        source_dist = labels[source] = [WINDOW] * n
        if prefix:
            if not heap_loaded:
                exec(_HEAP_SOURCE, globals())
                wanted = [0] * n
                heap_loaded = True
            search_heap(graph, source, prefix, source_dist, 0, wanted)
        source_dist[source] = source
        offset = dist[source] - source
        for target in targets - prefix:
            source_dist[target] = dist[target] - offset
    return labels
'''


_NEARBY_SOURCE = '''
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
'''


_DENSE_SOURCE = '''
def dense_heap_labels(graph, groups, distance_blocks):
    n = len(graph)
    count = len(groups)
    wide = max(64, n // 4)
    min_targets = min(map(len, groups.values()), default=128)
    dense_batch = 2 <= count <= 8 and min_targets >= 128
    if n >= 4096 and dense_batch:
        for root in groups:
            successor = (root - 1) % n
            if (successor in groups and len(graph[root]) <= 32
                    and max([(root - source) % n for source in groups]) < count
                    and successor in [edge & NODE_MASK for edge in graph[root]]):
                exec(_ORDERED_CHAIN_SOURCE, globals())
                labels = ordered_chain_labels(graph, groups, root, -1)
                if labels is not None:
                    return labels
    # The highest-numbered vertex can only have non-increasing edges.
    if n >= 256 and not graph[-1]:
        for node in groups:
            if min([edge & NODE_MASK for edge in graph[node][:8]], default=node + 1) <= node:
                break
        else:
            if (count > 1
                    and max(map(len, map(graph.__getitem__, groups))) >= wide
                    and min_targets >= 128):
                exec(_FORWARD_PREFIX_SOURCE, globals())
                labels = forward_prefix_labels(graph, groups)
            else:
                exec(_FORWARD_SOURCE, globals())
                labels = forward_labels(graph, groups)
            if labels is not None:
                return labels
    heap_loaded = False
    labels = {}
    if dense_batch:
        root = min(groups)
        exec(_NEARBY_SOURCE, globals())
        if sources_are_nearby(graph, groups, root):
            exec(_SHARED_SOURCE, globals())
            exec(_HEAP_SOURCE, globals())
            wanted = [0] * len(graph)
            return answer_shared(graph, groups, root, labels, wanted)

    # With several dense query blocks, a wide source can favor the broad
    # heap independently of the other sources' degrees.
    broad = n >= 4096 and count >= 3 and 8 * min_targets >= n
    for source, targets in groups.items():
        dist = labels[source] = [WINDOW] * len(graph)
        outgoing = graph[source]
        if (targets and count == 1 and len(outgoing) >= wide
                and [not graph[edge & NODE_MASK] for edge in outgoing].count(True) * 2 >= len(outgoing)):
            exec(_LEAF_HEAP_SOURCE, globals())
            search_leaf_heap(graph, source, targets, dist)
        elif (n >= 4096 and len(outgoing) < 64
              and (3 * len(targets) >= n
                   or broad and 5 * len(targets) >= n)
              or broad and len(outgoing) * 10 >= n
              and len(targets) * 2 >= len(outgoing)):
            if "search_broad" not in globals():
                exec(_BROAD_SOURCE, globals())
            search_broad(graph, source, dist)
        else:
            if not heap_loaded:
                exec(_HEAP_SOURCE, globals())
                heap_loaded = True
                wanted = [0] * len(graph)
            search_heap(graph, source, targets, dist, 0, wanted, not distance_blocks)
    return labels
'''

_MANY_SOURCES = '''
def answer_many_sources(graph, sources, destinations, weight, shift):
    weighted = weight is None
    n, q = len(graph), len(sources)
    if weighted and q >= 64 and q * 6 >= n:
        # Check the sample before rebuilding the distinct-source set here.
        r = q // 16
        p = [not graph[s] or not graph[t] for s, t in zip(sources[::r], destinations[::r])]
        if sum(p) * 4 >= len(p) and len(set(sources)) >= max(64, (n + 23) // 24):
            exec(_SMALL_COMPONENT_SOURCE, globals())
            return answer_small_components(graph, sources, destinations)
    answers = [-1] * q
    groups = {}
    for index, source in enumerate(sources):
        target = destinations[index]
        if source == target:
            answers[index] = 0
        else:
            # Allocate the group only for this source’s first nonself query.
            if not (row := groups.get(source)):
                row = groups[source] = []
            row.append((target, index))

    if weighted and n >= 8192 and len(groups) >= 64:
        exec(_COMPONENT_FILTER_SOURCE, globals())
        if (grouped_answers := try_many_heap(graph, groups, sources, destinations, answers)):
            return grouped_answers
    if weighted and groups:
        exec(_HEAP_SOURCE, globals())
    dist = [WINDOW] * n
    wanted = [0] * n if weighted else None
    offset = 0
    for source, targets in groups.items():
        pending = {target for target, _ in targets}
        # Labels from earlier searches lie above the current distance window.
        old_label = offset
        offset -= WINDOW
        if weighted:
            search_heap(graph, source, pending, dist, offset, wanted)
        else:
            search_uniform(graph, source, pending, dist, offset, weight)
        for target, index in targets:
            if (value := dist[target]) < old_label:
                answers[index] = (value - offset) >> shift
    return answers
'''


_COMPONENT_FILTER_SOURCE = '''
def try_many_heap(graph, groups, sources, destinations, answers):
    exec(_MANY_COMPONENT_SOURCE, globals())
    if len(sources) <= 4096:
        filter_component_queries(graph, groups, sources, destinations)
    if len(groups) >= 64 and max(map(len, map(graph.__getitem__, groups))) < 64:
        exec(_MANY_HEAP_SOURCE, globals())
        return answer_many_heap(graph, groups, answers)
'''


# Edgeless inputs and successful small agendas skip the general dispatcher.
_FEW_SOURCE = '''
def answer_few_sources(graph, sources, destinations, distinct_sources, weight, route):
    shift = NODE_BITS if weight is None else 0
    if len(distinct_sources) == 1:
        source, = distinct_sources
        groups = {source: set(destinations)}
    else:
        groups = {source: set() for source in distinct_sources}
        # Both set methods return None, so any drains the complete map.
        any(map(set.add, map(groups.__getitem__, sources), destinations))
    any(map(set.discard, groups.values(), groups))

    if weight is not None:
        labels = uniform_labels(graph, groups, weight)
    elif route == 1:
        exec(_LIGHT_SOURCE, globals())
        labels = _light_weight_labels(graph, groups)
        shift = 0
    elif route == 2 and min(map(len, groups.values()), default=128) >= 128:
        exec(_DISTANCE_BLOCK_SOURCE, globals())
        labels = distance_block_labels(graph, groups)
    else:
        labels = None
        if (len(graph) >= 1024 and 2 <= len(groups) <= 8
                and 8 <= sum(map(len, groups.values())) <= 64):
            exec(_SPARSE_TARGETS_SOURCE, globals())
            labels = sparse_target_labels(graph, groups)
        if labels is None:
            exec(_DENSE_SOURCE, globals())
            labels = dense_heap_labels(graph, groups, route == 2)
    if len(labels) == 1:
        dist = next(iter(labels.values()))
        return [-1 if (value := dist[target]) == WINDOW else value >> shift
                for target in destinations]
    return [-1 if (value := labels[source][target]) == WINDOW else value >> shift
            for source, target in zip(sources, destinations)]
'''


_SAMPLED_QUERY_SOURCE = '''
def prepare_sampled_queries(query_tokens, q, wide_uniform, sample):
    sources = None
    fields = query_tokens[::2]
    first = query_tokens[0]
    if len(sample) == 1 and fields.count(first) == q:
        sources = [int(first)] * q
    elif not wide_uniform:
        numeric_sources = {field: int(field) for field in sample}
        try:
            sources = list(map(numeric_sources.__getitem__, fields))
        except KeyError:
            # A source absent from the sample can appear later.
            pass
    if sources is not None:
        return sources, list(map(int, query_tokens[1::2]))
'''


_QUERY_SOURCE = '''
def prepare_queries(query_tokens, lines, q, wide_uniform):
    if lines is None and q >= 8192:
        sample = set(query_tokens[:64:2])
        sampled_sources = len(sample)
        if sampled_sources <= 4 and (not wide_uniform or sampled_sources == 1):
            exec(_SAMPLED_QUERY_SOURCE, globals())
            sampled = prepare_sampled_queries(query_tokens, q, wide_uniform, sample)
            if sampled is not None:
                return sampled
    queries = list(map(int, query_tokens))
    return queries[::2], queries[1::2]


def solve_graph(graph, q, sources, destinations, weight, route):
    distinct_sources = set(sources)
    if weight is None and q >= 1024 and len(distinct_sources) * 4 >= len(graph):
        exec(_CLOSED_EXITS_SOURCE, globals())
        exits = closed_exits(graph)
        if exits is not None:
            return answer_closed_exits(exits, sources, destinations)
    if len(distinct_sources) <= 8:
        exec(_FEW_SOURCE, globals())
        return answer_few_sources(graph, sources, destinations, distinct_sources, weight, route)
    shift = NODE_BITS if weight is None else 0
    exec(_MANY_SOURCES, globals())
    return answer_many_sources(graph, sources, destinations, weight, shift)

'''


def write_output(path, data):
    with open(path, "wb") as output:
        output.write(data)


_SMALL_AGENDA_SOURCE = '''
def solve_tiny_input(n, m, raw):
    tokens = raw.split()
    graph = [[] for _ in range(n)]
    edges = map(int, tokens[:3 * m])
    for source, target, weight in zip(edges, edges, edges):
        graph[source].append((weight << NODE_BITS) | target)
    queries = list(map(int, tokens[3 * m:]))
    return answer_small_agenda(graph, queries[::2], queries[1::2])


def answer_small_agenda(graph, sources, destinations):
    labels = {}
    mask = NODE_MASK
    bits = NODE_BITS
    unseen = WINDOW
    budget = 4096
    for source in set(sources):
        dist = labels[source] = [unseen] * len(graph)
        dist[source] = source
        agenda = [source]
        for key in agenda:
            node = key & mask
            if key != dist[node]:
                continue
            outgoing = graph[node]
            budget -= len(outgoing) + 1
            if budget < 0:
                return None
            distance = key - node
            for edge in outgoing:
                target = edge & mask
                candidate = distance + edge
                if candidate < dist[target]:
                    dist[target] = candidate
                    agenda.append(candidate)
    return [-1 if (value := labels[source][target]) == unseen else value >> bits
            for source, target in zip(sources, destinations)]
'''


_QUERY_REPLAY_SOURCE = '''
def tokenize_repeated(raw, q):
    lines = raw.rsplit(bytes((10,)), q + 1)
    raw = lines.pop(0)
    lines.pop()
    unique = dict.fromkeys(lines)
    return lines, unique, raw, b" ".join(unique).split()


def replay_queries(output, lines, unique):
    rendered = dict(zip(unique, output))
    return map(rendered.__getitem__, lines)
'''


_STREAMED_GRAPH_SOURCE = '''
def build_streamed_graph(n, m, raw, query_tokens):
    graph = [[] for _ in range(n)]
    limit = 3 * m
    light_step = 3 * (m // 16)
    road_step = 3 * max(1, m // 24)
    sample_road = 3 * n <= m <= 5 * n
    light_misses = 0
    short_weights = True
    radix = 1 << NODE_BITS
    newline = bytes((10,))
    offset = start = 0
    size = len(raw)
    trailing = None
    while offset < limit:
        end = start + 16384
        if end < size:
            end = raw.rfind(newline, start, end) + 1
            if end <= start:
                end = raw.find(newline, start) + 1 or size
        chunk = raw[start:end].split()
        if trailing:
            chunk[:0] = trailing
            trailing = None
        remaining = limit - offset
        used = len(chunk)
        if used >= remaining:
            if query_tokens is None:
                query_tokens = chunk[remaining:]
                if end < size:
                    query_tokens.extend(raw[end:].split())
            del chunk[remaining:]
            used = remaining
        elif extra := used % 3:
            used -= extra
            trailing = chunk[used:]
            del chunk[used:]
        if light_misses <= 1:
            sample = chunk[(2 - offset) % light_step::light_step]
            light_misses += len(sample) - sample.count(b"0") - sample.count(b"1") - sample.count(b"2")
        if sample_road and short_weights:
            sample = chunk[(2 - offset) % road_step::road_step]
            short_weights = max(map(len, sample), default=0) <= 5
        edges = map(int, chunk)
        for source, target, weight in zip(edges, edges, edges):
            graph[source].append(weight * radix + target)
        del edges, chunk
        offset += used
        start = end
    route = 1 if light_misses <= 1 else 2 if sample_road and short_weights else 0
    return graph, query_tokens, route

'''


_SMALL_COMPONENT_SOURCE = '''
def dense_agenda(graph, groups, answers, labels, destinations):
    # Every improvement leaves a pending visit. A vertex already in the
    # queue will use its latest label when visited. Processed entries also
    # identify the labels to reset before the next source.
    mask, bits = NODE_MASK, NODE_BITS
    budget = 262144
    # Grant credit for live queries, with a per-source cap on repetitions.
    credit = 1024 - budget
    pending = bytearray(len(graph))
    for source, targets in groups:
        count = len(targets)
        credit += (count if count < 64 else 64) * 8
        stop = -credit if credit < 0 else 0
        labels[source] = source
        pending[source] = 1
        queue = [source]
        for node in queue:
            pending[node] = 0
            row = graph[node]
            budget -= len(row) + 1
            if budget < stop:
                return source, targets
            base = labels[node] - node
            for edge in row:
                target = edge & mask
                candidate = base + edge
                if candidate < labels[target]:
                    labels[target] = candidate
                    if not pending[target]:
                        pending[target] = 1
                        queue.append(target)
        for index in targets:
            value = labels[destinations[index]]
            if value is not WINDOW:
                answers[index] = value >> bits
        for node in queue:
            labels[node] = WINDOW
    return None

def answer_small_components(graph, sources, destinations):
    n = len(graph)
    mask = NODE_MASK
    bits = NODE_BITS
    answers = [-1] * len(sources)
    groups = []
    # Keep groups in first-seen order. An index already identifies its
    # destination, so the group stores only the original answer positions.
    by_source = [None] * n
    from itertools import chain as chain_rows
    incoming = set(map(mask.__and__, chain_rows.from_iterable(graph)))
    for index, (source, target) in enumerate(zip(sources, destinations)):
        if source == target:
            answers[index] = 0
        elif graph[source] and target in incoming:
            targets = by_source[source]
            if targets is None:
                targets = by_source[source] = []
                groups.append((source, targets))
            targets.append(index)
    dist = [WINDOW] * n
    pending_groups = groups
    if len(sources) >= n and len(groups) >= 64:
        pending_groups = iter(pending_groups)
        interrupted = dense_agenda(graph, pending_groups, answers, dist, destinations)
        if interrupted is None:
            return answers
        # Keep completed answers and restart the interrupted source.
        dist = [WINDOW] * n
        pending_groups = chain_rows((interrupted,), pending_groups)
    for source, targets in pending_groups:
        pending = set(map(destinations.__getitem__, targets))
        dist[source] = source
        heap = [source]
        # Use each improvement as a reset ticket to avoid testing for
        # first discovery in the inner loop.
        touched = [source]
        while heap:
            key = heappop(heap)
            node = key & mask
            if key is not dist[node]:
                continue
            if node in pending:
                pending.remove(node)
                if not pending:
                    break
            base = key - node
            for edge in graph[node]:
                target = edge & mask
                candidate = base + edge
                if candidate < dist[target]:
                    touched.append(target)
                    dist[target] = candidate
                    heappush(heap, candidate)
        for index in targets:
            value = dist[destinations[index]]
            if value is not WINDOW:
                answers[index] = value >> bits
        for node in touched:
            dist[node] = WINDOW
    return answers
'''


_MANY_COMPONENT_SOURCE = '''
def filter_component_queries(graph, groups, sources, destinations):
    # Keep this sampling code with the component filter in its deferred slice.
    sample = range(0, len(sources), max(1, len(sources) // 16))
    if sum(abs(sources[i] - destinations[i]) > 256 for i in sample) * 2 < len(sample):
        return
    mask = NODE_MASK
    for node in range(0, len(graph), max(1, len(graph) // 32)):
        if any(abs((edge & mask) - node) > 256 for edge in graph[node]):
            return

    # Merge contiguous vertex ranges until all arcs are internal.
    stops = []
    start = end = 0
    for node, row in enumerate(graph):
        for edge in row:
            target = edge & mask
            if target > end:
                end = target
            elif target < start:
                while stops and stops[-1] > target:
                    stops.pop()
                start = stops[-1] if stops else 0
        if node == end:
            start = end = node + 1
            stops.append(start)
    if len(stops) == 1:
        return
    component = [0] * len(graph)
    for index, stop in enumerate(stops):
        start = stops[index - 1] if index else 0
        component[start:stop] = [index] * (stop - start)
    for source, targets in list(groups.items()):
        local = [(target, answer) for target, answer in targets
                 if component[target] == component[source]]
        if local:
            groups[source] = local
        else:
            del groups[source]

'''


_MANY_HEAP_SOURCE = '''
def answer_many_heap(graph, groups, answers):
    if len(answers) >= 8192 and len(answers) >= 64 * len(groups):
        exec(_MANY_BUCKET_SOURCE, globals())
        if try_many_buckets(graph, groups, answers):
            return answers
    mask = NODE_MASK
    bits = NODE_BITS
    dist = [WINDOW] * len(graph)
    wanted = [0] * len(graph)
    pop = heappop
    push = heappush
    for source, targets in groups.items():
        if not graph[source]:
            continue
        stamp = source + 1
        remaining = 0
        for target, _ in targets:
            if wanted[target] != stamp:
                wanted[target] = stamp
                remaining += 1
        dist[source] = source
        heap = [source]
        # A successful relaxation may add a reset ticket for the same
        # vertex twice. Clearing a label twice is harmless and avoids an
        # extra first-touch check inside the relaxation loop.
        touched = [source]
        while heap:
            key = pop(heap)
            node = key & mask
            if key is not dist[node]:
                continue
            if wanted[node] == stamp:
                remaining -= 1
                if not remaining:
                    break
            base = key - node
            for edge in graph[node]:
                target = edge & mask
                candidate = base + edge
                if candidate < dist[target]:
                    dist[target] = candidate
                    touched.append(target)
                    onward = graph[target]
                    if len(onward) <= 1 and wanted[target] != stamp:
                        if not onward:
                            continue
                        following, = onward
                        candidate += following - target
                        target = following & mask
                        if candidate >= dist[target]:
                            continue
                        dist[target] = candidate
                        touched.append(target)
                    push(heap, candidate)
        for target, index in targets:
            value = dist[target]
            if value is not WINDOW:
                answers[index] = value >> bits
        for node in touched:
            dist[node] = WINDOW
    return answers
'''

_ROAD_BROAD_SOURCE = '''
_road_blocks_failed = False

def try_broad_blocks(graph, source, dist):
    global _road_blocks_failed
    # A failed trial restarts in the heap. Keep that cost to one trial
    # across the query's source groups.
    if _road_blocks_failed:
        return False
    bits = NODE_BITS
    mask = NODE_MASK
    width = bits + 7
    # A sample selects the queue only. Check the label range at each insertion,
    # and restart in the heap if the bounded search cannot finish.
    if any(len(row) > 16 or max(row, default=0) >= 1 << (bits + 15)
           for row in graph[::max(1, len(graph) // 16)]):
        return False
    budget = 3 * len(graph)
    buckets = [[] for _ in range(1024)]
    dist[source] = source
    buckets[0].append(source)
    try:
        for bucket in buckets:
            for key in bucket:
                node = key & mask
                if key is not dist[node]:
                    continue
                row = graph[node]
                degree = len(row)
                budget -= 1 + degree
                if degree > 64 or budget < 0:
                    _road_blocks_failed = True
                    dist[:] = [WINDOW] * len(graph)
                    return False
                base = key - node
                for edge in row:
                    target = edge & mask
                    candidate = base + edge
                    if candidate < dist[target]:
                        buckets[candidate >> width].append(candidate)
                        dist[target] = candidate
    except IndexError:
        _road_blocks_failed = True
        dist[:] = [WINDOW] * len(graph)
        return False
    return True
'''

_MANY_BUCKET_SOURCE = '''
def try_many_buckets(graph, groups, answers):
    if any(max(row, default=0) >= 1 << (NODE_BITS + 10)
           for row in graph[::max(1, len(graph) // 16)]):
        return False
    mask = NODE_MASK
    bits = NODE_BITS
    width = bits + 8
    unseen = WINDOW
    labels = [unseen] * len(graph)
    buckets = [[] for _ in range(64)]
    # Bound speculative work across all groups by both graph and query size.
    # Each scanned edge also pays for at most one queued relaxation and reset.
    # Completed groups have exact answers if a later group falls back.
    budget = min(7 * len(graph), 4 * len(answers))
    try:
        for source, targets in groups.items():
            labels[source] = source
            touched = [source]
            buckets[0].append(source)
            for bucket in buckets:
                if not bucket:
                    continue
                for key in bucket:
                    node = key & mask
                    if labels[node] is not key:
                        continue
                    row = graph[node]
                    budget -= len(row) + 1
                    if budget < 0:
                        return False
                    base = key - node
                    for edge in row:
                        target = edge & mask
                        candidate = base + edge
                        if candidate < labels[target]:
                            buckets[candidate >> width].append(candidate)
                            labels[target] = candidate
                            touched.append(target)
                bucket.clear()
            for target, index in targets:
                value = labels[target]
                if value is not unseen:
                    answers[index] = value >> bits
            for node in touched:
                labels[node] = unseen
    except IndexError:
        return False
    return True
'''

def main():
    global NODE_BITS, NODE_MASK, WINDOW, heapify, heappop, heappush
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
        data = b"".join([b"0\n" if s == t else b"-1\n" for s, t in zip(values, values)])
        write_output(output_path, data)
        posix._exit(0)

    import gc

    gc.disable()
    NODE_BITS = (n - 1).bit_length()
    NODE_MASK = (1 << NODE_BITS) - 1
    WINDOW = 10**18 << NODE_BITS

    if n <= 128 and m <= 256 and q <= 128:
        exec(_SMALL_AGENDA_SOURCE, globals())
        answers = solve_tiny_input(n, m, raw)
        if answers is not None:
            write_output(output_path, "\n".join(map(str, answers)).encode())
            posix._exit(0)

    lines = query_tokens = None
    # A query line is at most 12 bytes, including its LF.
    if q >= 8192 and raw.endswith(b"\n") and (
            (distinct := len(set(raw[-780:].rsplit(b"\n", 65)[1:-1]))) <= 32
            or q >= 16384 and len(set(raw[-3084:].rsplit(b"\n", 257)[1:-1])) <= 64
            or q <= 24000 and distinct <= 62
            and len(set(raw[-12300:].rsplit(b"\n", 1025)[1:-1])) <= 700):
        exec(_QUERY_REPLAY_SOURCE, globals())
        lines, unique, raw, query_tokens = tokenize_repeated(raw, q)


    # Batch setup pays off on larger edge lists. A wide-weight workload
    # with many different query sources can favor the bulk split.
    if (m >= 16384 and (weights := raw[:512].split()[2:-1:3])
            and weights.count(weights[0]) != len(weights)
            and (lines is not None or q < m // 2 or max(map(len, weights)) <= 9
                 or len(set(raw[-512:].rsplit(None, 64)[1::2])) <= 8)):
        exec(_STREAMED_GRAPH_SOURCE, globals())
        from _heapq import heapify, heappop, heappush
        graph, query_tokens, route = build_streamed_graph(n, m, raw, query_tokens)
        weight = None
        del raw
    else:
        first_query = 3 * m
        if lines is None:
            tokens = raw.split(None, first_query)
            query_tokens = tokens.pop().split()
        else:
            tokens = raw.split()
        del raw
        exec(_BULK_GRAPH_SOURCE, globals())
        graph, weight, route = build_bulk_graph(n, m, tokens, first_query)
    exec(_QUERY_SOURCE, globals())
    wide_uniform = weight is not None and weight >= 1 << 30
    sources, destinations = prepare_queries(query_tokens, lines, q, wide_uniform)
    answers = solve_graph(graph, q, sources, destinations, weight, route)
    if lines is None and answers:
        data = (b"%d" + b"\n%d" * (len(answers) - 1)) % tuple(answers)
    else:
        output = map(str, answers)
        if lines is not None:
            output = replay_queries(output, lines, unique)
        data = "\n".join(output).encode()
    write_output(output_path, data)
    posix._exit(0)


if __name__ == "__main__":
    main()

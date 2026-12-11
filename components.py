"""Connectivity labels for the exhausted sparse search."""


def component_labels(graph, reverse, mask):
    n = len(graph)
    if n >= 16384 and all(abs((edge & mask) - node) < n // 2
                          for node in range(0, n, n // 64)
                          for edge in graph[node]):
        # Keep only boundaries that no edge crosses in either direction.
        # One interval may contain multiple weak components.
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
        if len(stops) > 1:
            component = [0] * n
            start = 0
            for end in stops:
                component[start:end] = [start] * (end - start)
                start = end
            return component

    # A forward search cannot reach a different weak component.
    component = [-1] * len(graph)
    for root in range(len(graph)):
        if component[root] >= 0:
            continue
        component[root] = root
        queue = [root]
        for node in queue:
            for row in (graph[node], reverse[node]):
                for edge in row:
                    neighbor = edge & mask
                    if component[neighbor] < 0:
                        component[neighbor] = root
                        queue.append(neighbor)
    return component

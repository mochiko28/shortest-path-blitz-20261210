import os
import sys
from heapq import heappop, heappush
from itertools import islice


NODE_BITS = 15
NODE_MASK = (1 << NODE_BITS) - 1
# A finite shortest path never needs more than N - 1 edges.
INF = 10**18


def build_graph(n, m, values):
    graph = [[] for _ in range(n)]
    edges = islice(values, 3 * m)
    for u, v, weight in zip(edges, edges, edges):
        graph[u].append((v, weight))
    return graph


def shortest_paths(graph, q, values):
    answers = [-1] * q
    groups = {}
    for i, (source, target) in enumerate(zip(values, values)):
        if source == target:
            answers[i] = 0
        elif graph[source]:
            targets = groups.get(source)
            if targets is None:
                targets = groups[source] = {}
            indices = targets.get(target)
            if indices is None:
                targets[target] = [i]
            else:
                indices.append(i)

    dist = [INF] * len(graph)
    for source, targets in groups.items():
        dist[source] = 0
        touched = [source]
        heap = [source]
        while heap:
            key = heappop(heap)
            node = key & NODE_MASK
            distance = key >> NODE_BITS
            if distance != dist[node]:
                continue
            indices = targets.pop(node, None)
            if indices is not None:
                for i in indices:
                    answers[i] = distance
                if not targets:
                    break
            for target, weight in graph[node]:
                candidate = distance + weight
                previous = dist[target]
                if candidate < previous:
                    if previous == INF:
                        touched.append(target)
                    dist[target] = candidate
                    heappush(heap, (candidate << NODE_BITS) | target)
        for node in touched:
            dist[node] = INF
    return answers


def write_output(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o666)
    written = os.write(fd, data)
    if written < len(data):
        remaining = memoryview(data)[written:]
        while remaining:
            remaining = remaining[os.write(fd, remaining):]
    os.close(fd)


def main():
    if len(sys.argv) > 1:
        input_path, output_path = sys.argv[1:]
    else:
        name, = os.listdir("/input")
        input_path = "/input/" + name
        output_path = "/output/" + name[:-3] + ".out"

    with open(input_path, "rb") as input_file:
        values = iter(list(map(int, input_file.read().split())))
    n, m, q = next(values), next(values), next(values)
    if m:
        graph = build_graph(n, m, values)
        answers = shortest_paths(graph, q, values)
        data = ("\n".join(map(str, answers)) + "\n").encode()
    else:
        data = b"".join(b"0\n" if s == t else b"-1\n" for s, t in zip(values, values))
    write_output(output_path, data)
    os._exit(0)


if __name__ == "__main__":
    main()

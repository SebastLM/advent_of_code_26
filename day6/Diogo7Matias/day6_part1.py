from collections import defaultdict, deque

def is_edge(node, graph):
    return len(graph[node]) < 4

with open("day6.input", 'r') as f:
    graph = defaultdict(set)
    for line in f.readlines():
        node = line.split('-')[0]
        adjs = line.split('-')[1].strip().split(',')
        graph[node].update(adjs)
        for adj in adjs:
            graph[adj].add(node)

    queue = deque(graph.items())
    layer = {}
    visited = []
    round = 0
    round_size = len(queue)
    while queue:
        if len(visited) == round_size:
            round += 1
            round_size = len(queue)
            visited = []

        node, adjs = queue.popleft()
        visited.append(node)
        if is_edge(node, graph):
            layer[node] = 0
            continue

        for adj in adjs:
            if layer.get(adj) is not None and layer[adj] + 1 == round:
                layer[node] = round
                break

        if layer.get(node) is None:
            queue.append((node, adjs))

s = sorted(layer.items(), key=lambda item: item[1])
print(s[-1][0])

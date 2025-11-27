def read_input(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()

    n = int(lines[0])
    preds = [[] for _ in range(n + 1)]
    idx = 1
    for v in range(1, n + 1):
        while True:
            parts = list(map(int, lines[idx].split()))
            idx += 1
            for i in range(0, len(parts) - 1, 2):
                u, w = parts[i], parts[i + 1]
                preds[v].append((u, w))
            if parts[-1] == 0:
                break
    source = int(lines[idx])
    target = int(lines[idx + 1])
    return n, preds, source, target


def ford_bellman(n, preds, source, target):
    infinity = float('inf')
    dist = [infinity] * (n + 1)
    prev = [None] * (n + 1)
    dist[source] = 0
    for _ in range(n - 1):
        for v in range(1, n + 1):
            for u, w in preds[v]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    prev[v] = u
    if dist[target] == infinity:
        return None, None
    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        curr = prev[curr]
    path.reverse()
    return path, dist[target]


def write_output(filename, path, total_weight):
    with open(filename, 'w') as file:
        if path is None:
            file.write("N\n")
        else:
            file.write("Y\n")
            file.write(" ".join(map(str, path)) + "\n")
            file.write(str(total_weight) + "\n")


def main():
    n, preds, source, target = read_input('in_ThirdLab.txt')
    path, total_weight = ford_bellman(n, preds, source, target)
    write_output('out_ThirdLab.txt', path, total_weight)


if __name__ == "__main__":
    main()

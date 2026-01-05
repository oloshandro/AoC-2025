from functools import lru_cache


def parse_input(path):
    graph = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            node, edges_str = line.split(":")
            node = node.strip()
            edges = edges_str.strip().split()
            graph[node] = edges
    return graph


def count_all_paths(graph, start, target):
    paths = []

    def dfs(node, path):
        if node == target:
            paths.append(path)
            return
        for nei in graph.get(node, []):
            if nei not in path:  # Avoid cycles
                dfs(nei, path + [nei])
    
    dfs(start, [start])
    return len(paths)

# part 2: to add only the paths with both 'dac' and 'fft' in visited set

def count_paths_with_dac_and_fft(graph, start="svr", target="out"):
    @lru_cache(maxsize=None)
    def dfs(node, seen_dac, seen_fft):
        # update flags when we are at this node
        if node == "dac":
            seen_dac = True
        if node == "fft":
            seen_fft = True

        # reached the sink:
        if node == target:
            return 1 if (seen_dac and seen_fft) else 0

        total = 0
        for nei in graph.get(node, []):
            total += dfs(nei, seen_dac, seen_fft)
        return total

    return dfs(start, False, False)


def count_paths_with_dac_and_fft(graph, start="svr", target="out"):
    """
    Returns (total_paths, paths_with_dac_and_fft)
    from `start` to `target`.
    """
    memo = {}        # (node, seen_dac, seen_fft) -> (total, special)
    visiting = set() # for cycle detection

    def dfs(node, seen_dac, seen_fft):
        # update flags for this node
        if node == "dac": 
            seen_dac = True
        if node == "fft":
            seen_fft = True

        state = (node, seen_dac, seen_fft)

        # memoized?
        if state in memo:
            return memo[state]

        # cycle detection: if re-enter same state while exploring → cycle
        if state in visiting:
            return (0, 0)

        visiting.add(state)

        # base case: reached the sink
        if node == target:
            total = 1           # one path ends here
            special = 1 if (seen_dac and seen_fft) else 0
            res = (total, special)
            memo[state] = res
            visiting.remove(state)
            return res

        # recursive case
        total = 0
        special = 0
        for nei in graph.get(node, []):
            t, s = dfs(nei, seen_dac, seen_fft)
            total += t
            special += s

        res = (total, special)
        memo[state] = res
        visiting.remove(state)
        return res

    return dfs(start, False, False)



graph = parse_input("AoC_2025/day_11/test_data.txt")
count = count_all_paths(graph, "you", "out")
print("Total Number of Paths:", count)
specific_count_alt = count_paths_with_dac_and_fft(graph, "svr", "out")
print("Number of Paths through 'dac' and 'fft' (alt):", specific_count_alt)
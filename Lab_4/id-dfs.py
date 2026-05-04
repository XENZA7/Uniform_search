def depth_limited_search(graph, node, depth_limit, visited):
    if depth_limit < 0:
        return

    visited.append(node)

    if depth_limit == 0:
        return

    for neighbor in graph.get(node, []):
        depth_limited_search(graph, neighbor, depth_limit - 1, visited)


def iddfs(graph, start, max_depth):
    """
    Returns traversal per depth (correct IDDFS behavior)
    """
    result = {}

    for depth in range(max_depth + 1):
        visited = []
        depth_limited_search(graph, start, depth, visited)
        result[depth] = visited

    return result
def find_max_depth(graph, node, depth=0):
    if not graph.get(node):
        return depth
    return max(find_max_depth(graph, child, depth+1) for child in graph[node])

max_depth = find_max_depth(graph, start_node)
print("Max depth:", max_depth)
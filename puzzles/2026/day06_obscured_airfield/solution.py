from collections import defaultdict, namedtuple

Node = namedtuple('Node', ['name', 'dist'])


def explore(g: dict[str, list[str]], v: str) -> bool:
    """
    Given a graph g and starting vector v, visit every other node and determine if v is in the center
    of the graph.

    This determination assumes that the graph has a middle (nxn graph where n is a positive odd number).

    To determine, track the distance from v to each node.  When done, the middle node's four largest
    distances should be the same.  The middle node is the only one that can make this claim.

    :param g: A graph of nodes (adjacency matrix) as a dictionary
    :param v: A string representing the label of the vector being processed.
    :return: True, if v is in the middle.  False, otherwise.
    """
    q = [Node(v, 0)]
    visited = set()
    visited_dists = list()

    neighbors = g[v]
    while q:
        curr_node = q.pop(0)
        visited.add(curr_node.name)
        visited_dists.append(curr_node.dist)
        curr_neighbors = g[curr_node.name]
        for n in curr_neighbors:
            node_to_enqueue = Node(n, curr_node.dist + 1)
            if node_to_enqueue in q or n in visited:
                continue
            q.append(node_to_enqueue)

    visited_dists.sort(reverse=True)
    if len(set(visited_dists[:4])) == 1:
        return True
    return False


def main():
    g = defaultdict(set)
    with open("input.txt") as f:
        for line in f.readlines():
            parts = line.strip().split("-")
            k = parts[0]
            neighbors = parts[1].split(",")
            g[k].update(neighbors)

            for n in neighbors:
                g[n].add(k)

    for v in g.keys():
        if explore(g, v):
            print(v)


if __name__ == '__main__':
    main()

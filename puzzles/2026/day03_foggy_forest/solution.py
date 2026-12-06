TREE = '#'


def main():
    tree_map = []
    found = set()
    with open("input.txt") as f:
        for line in f.readlines():
            tree_map.append(list(line.strip()))

    if len(tree_map) == 0:
        print(0)
        return

    for r in range(0, len(tree_map) - 1):
        for c in range(0, len(tree_map[r]) - 1):
            # Track the index of the top-left portion of the square.

            if tree_map[r][c] != TREE:
                continue

            # From here, we're going to walk the max steps in each direction and look for corresponding trees
            c_max = len(tree_map) - c - 1
            r_max = len(tree_map) - r - 1
            dist_from_coord = 1  # Current steps away from our top-left coordinate
            while dist_from_coord <= c_max and dist_from_coord <= r_max:
                # Walk until we can't go any further right or down
                print(f"Evaluating ({r}, {c + dist_from_coord}) = {tree_map[r][c + dist_from_coord]} "
                      f"({r + dist_from_coord}, {c}) = {tree_map[r + dist_from_coord][c]} "
                      f"({r + dist_from_coord}, {c + dist_from_coord}) = {tree_map[r + dist_from_coord][c + dist_from_coord]}")
                if tree_map[r][c + dist_from_coord] == TREE \
                        and tree_map[r + dist_from_coord][c] == TREE \
                        and tree_map[r + dist_from_coord][c + dist_from_coord] == TREE:
                    # We found a tree in each corner.
                    # Identify this square by a tuple of coordinates for the top-left and bottom-right.
                    # This is so we can distinguish two or more squares that all share the same top-left coordinate.
                    found_marker = ((r, c), (r + dist_from_coord, c + dist_from_coord))
                    found.add(found_marker)
                dist_from_coord += 1

    print(len(found))


if __name__ == '__main__':
    main()

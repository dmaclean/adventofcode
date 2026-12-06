from enum import StrEnum

TREE = '#'


class TreeLocation(StrEnum):
    TOP_LEFT = "TOP_LEFT"
    TOP_RIGHT = "TOP_RIGHT"
    BOTTOM_RIGHT = "BOTTOM_RIGHT"
    BOTTOM_LEFT = "BOTTOM_LEFT"


def find_next_tree(tree_map: list[list[str]], r: int, c: int, loc: TreeLocation, dist: int, num_over: int) -> list[tuple[int, int]] | None:
    num_down = dist - num_over

    max_c = len(tree_map[0])
    max_r = len(tree_map)
    if loc == TreeLocation.TOP_LEFT:
        r_coord = r + num_down
        c_coord = c + num_over
        if c_coord >= max_c or r_coord >= max_r:
            # Does this go off the map?
            return None
        if tree_map[r_coord][c_coord] == TREE:
            val = find_next_tree(tree_map, r_coord, c_coord, TreeLocation.TOP_RIGHT, dist, num_over)
            return result_as_set(c_coord, r_coord, val)
    elif loc == TreeLocation.TOP_RIGHT:
        _num_over = num_down
        _num_down = num_over
        r_coord = r + _num_down
        c_coord = c - _num_over
        if c_coord < 0 or r_coord >= max_c:
            # Does this go off the map?
            return None
        if tree_map[r_coord][c_coord] == TREE:
            val = find_next_tree(tree_map, r_coord, c_coord, TreeLocation.BOTTOM_RIGHT, dist, num_over)
            return result_as_set(c_coord, r_coord, val)
    elif loc == TreeLocation.BOTTOM_RIGHT:
        _num_up = num_down
        r_coord = r - _num_up
        c_coord = c - num_over
        if c_coord < 0 or r_coord < 0:
            # Does this go off the map?
            return None
        if tree_map[r_coord][c_coord] == TREE:
            val = find_next_tree(tree_map, r_coord, c_coord, TreeLocation.BOTTOM_LEFT, dist, num_over)
            return result_as_set(c_coord, r_coord, val)
    elif loc == TreeLocation.BOTTOM_LEFT:
        _num_up = num_over
        _num_over = num_down
        r_coord = r - _num_up
        c_coord = c + _num_over
        if c_coord >= max_c or r_coord < 0:
            return None
        if tree_map[r_coord][c_coord] == TREE:
            return [(r_coord, c_coord)]

    return None


def result_as_set(c_coord: int, r_coord: int, val: list[tuple[int, int]] | None) -> list[tuple[int, int]]:
    if not val:
        return None
    result = [(r_coord, c_coord)]
    result.extend(val)
    return result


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
            # while dist_from_coord <= c_max and dist_from_coord <= r_max:
            while dist_from_coord < len(tree_map):
                for num_over in range(1, dist_from_coord + 1):
                    result = find_next_tree(tree_map, r, c, TreeLocation.TOP_LEFT, dist_from_coord, num_over)
                    if result:
                        # We found a tree in each corner.
                        # Identify this square by a tuple of coordinates for the top-left and bottom-right.
                        # This is so we can distinguish two or more squares that all share the same top-left coordinate.
                        found_marker = tuple(result)
                        if found_marker in found:
                            print(f"Already found {found_marker}")
                        found.add(tuple(found_marker))
                dist_from_coord += 1

    print(len(found))


if __name__ == '__main__':
    main()

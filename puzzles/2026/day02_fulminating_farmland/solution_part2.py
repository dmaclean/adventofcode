from collections import defaultdict

WAYPOINT_PATTERN = "roygbv"
W_LEN = len(WAYPOINT_PATTERN)


def program_as_num_available_by_dest(program: str) -> dict[str, int]:
    """
    Convert a program string into a dict of letter occurrences keyed by the letter.

    :param program: The string representation of the program
    """
    d = defaultdict(int)
    for p in program:
        d[p] += 1
    return d


def extract_farthest_dest(program: dict[str, int], waypoint: str) -> tuple[str, int]:
    """
    Determine the farthest possible destination waypoint you could go to given the remaining
    letters in the program.

    :param program: The program dict containing letters and how many are left
    :param waypoint: Current waypoint
    :return: Tuple of [farthest waypoint, distance of waypoint]
    """
    # Prefer the same letter if available
    count = program[waypoint]
    if count > 0:
        return waypoint, W_LEN

    # Start working backwards
    # For example, next best for "r" would be "v", then "b", ...
    for i in range(1, 6):
        idx = WAYPOINT_PATTERN.index(waypoint)
        count = program[WAYPOINT_PATTERN[idx - i]]
        if count > 0:
            return WAYPOINT_PATTERN[idx - i], W_LEN - i

    raise Exception("Shouldn't get here :(")


def main():
    with open("input.txt") as f:
        prog_str = f.readline().strip()
        program: dict[str, int] = program_as_num_available_by_dest(prog_str)

        dist = 0
        curr_waypoint = "r"
        while sum(program.values()) > 0:
            farthest_dest, dist_for_turn = extract_farthest_dest(program, curr_waypoint)
            print(f"Current waypoint is {curr_waypoint} "
                  f"with farthest dest {farthest_dest} "
                  f"at dist {dist_for_turn}, "
                  f"{program[farthest_dest] - 1} left")
            dist += dist_for_turn
            curr_waypoint = farthest_dest
            program[farthest_dest] -= 1
        print(dist)


if __name__ == '__main__':
    main()

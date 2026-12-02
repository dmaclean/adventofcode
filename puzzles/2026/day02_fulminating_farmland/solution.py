from typing import Generator


def waypoints() -> Generator:
    w = "roygbv"
    position = 0
    while True:
        yield w[position % 6]
        position += 1


def main():
    with open("input.txt") as f:
        program = f.readline().strip()

        dist = 0
        waypoints_gen = waypoints()
        skipped = False
        cnt = 1
        for next_dest in program:
            print(f"Next dest is {next_dest} ({cnt} / {len(program)})")
            dist_for_turn = 0
            for curr_waypoint in waypoints_gen:
                # print(f"Current waypoint is {curr_waypoint} (skipped = {skipped})")
                if not skipped:
                    # Do this because this waypoint is your "current position"
                    skipped = True
                    continue
                dist_for_turn += 1
                dist += 1
                if curr_waypoint == next_dest:
                    # print(f"Found next waypoint after traveling {dist_for_turn}")
                    break
            cnt += 1
        print(dist)


if __name__ == '__main__':
    main()

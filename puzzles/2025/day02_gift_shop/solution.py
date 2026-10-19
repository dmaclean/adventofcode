from collections import namedtuple
from typing import Any, List

id_range = namedtuple("IdRange", ["start", "end"])


def main():
    ranges = _parse_input("input.txt")

    keep = []
    for r in ranges:
        for i in range(r.start, r.end + 1):
            val = str(i)
            if len(val) % 2 != 0:
                # Anything that has an odd-numbered length can' repeat twice
                continue

            half_idx = int(len(val) / 2)
            if val[:half_idx] == val[half_idx:]:
                print(f"Found invalid id {val} in range {r.start}-{r.end}")
                keep.append(i)

    print(sum(keep))


def _parse_input(filename: str = "input.txt") -> List[id_range]:
    ranges = []
    with open(filename) as f:
        for line in f.readlines():
            parts = line.strip().split(",")
            for part in parts:
                sub_parts = part.split("-")
                rng = id_range(int(sub_parts[0]), int(sub_parts[1]))
                ranges.append(rng)

    return ranges


if __name__ == '__main__':
    main()

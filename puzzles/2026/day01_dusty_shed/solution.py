from collections import defaultdict
from functools import reduce


def main():
    inventory: dict[int, int] = defaultdict(int)
    with open("input.txt") as f:
        for line in f.readlines():
            inventory[int(line.strip())] += 1

    sorted_inventory = sorted(inventory.items(), key=lambda item: item[1], reverse=True)
    top_3 = [x[0] for x in sorted_inventory][:3]
    print(reduce(lambda a, b: a * b, top_3))


if __name__ == '__main__':
    main()

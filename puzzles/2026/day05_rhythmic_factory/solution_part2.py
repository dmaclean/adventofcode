distinct_nums = set()  # Numbers we've seen so far
q = []  # Queue for maintaining BFS


def parse_input(full_input: str) -> list[str]:
    parts = full_input.split(" ")
    return [part.strip().replace("[", "").replace("]", "") for part in parts]


def process_op(screen: str, op: str) -> str:
    """
    Given an op and the current screen display, determine what will be on the screen after applying this op.

    :param screen: The current screen display
    :param op: The operation to apply
    :return: The new screen display
    """
    new_val = None
    if op[0] == "*":
        new_val = str(int(screen) * int(op[1:]))
    elif op[0] == "/":
        new_val = str(int(screen) // int(op[1:]))  # Should be rounded down
    elif len(op) >= 4 and op[1:3] == "->":
        from_val = op[0]
        to_val = op[3:]
        new_val = screen.replace(from_val, to_val)
    elif op == "oct":
        as_octal = oct(int(screen))
        new_val = as_octal[2:]
    elif op == "bksp":
        if len(screen) == 1:
            new_val = "0"
        else:
            new_val = screen[:-1]
    else:
        # should just be a number
        if screen == "0":
            new_val = op
        else:
            new_val = screen + op

    if len(new_val) > 4:
        return screen
    return new_val


def determine_screens(ops: list[str]) -> list[str]:
    results = []
    while q:
        screen = q.pop()
        for op in ops:
            new_screen = process_op(screen, op)
            if new_screen not in distinct_nums:
                distinct_nums.add(new_screen)
                results.append(new_screen)
                q.append(new_screen)

    return results


def main():
    raw_ops = None
    with open("input.txt") as f:
        raw_ops = parse_input(f.readline())

    distinct_nums.add("0")
    q.append("0")
    results = determine_screens(raw_ops)

    print(sum(set([int(r) for r in results])))


if __name__ == '__main__':
    main()

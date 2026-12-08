distinct_nums = set()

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
    if op[0] == "*":
        new_val = int(screen) * int(op[1:])
        return str(new_val)
    elif op[0] == "/":
        new_val = int(screen) // int(op[1:])  # Should be rounded down
        return str(new_val)
    elif len(op) >= 4 and op[1:3] == "->":
        from_val = op[0]
        to_val = op[3:]
        return screen.replace(from_val, to_val)
    elif op == "oct":
        as_octal = oct(int(screen))
        return as_octal[2:]
    elif op == "bksp":
        if len(screen) == 1:
            return "0"
        return screen[:-1]
    else:
        # should just be a number
        if screen == "0":
            return op
        return screen + op


def determine_screens(ops: list[str], screen: str, presses_left: int, buttons_pressed: list[str]) -> list[str]:
    if presses_left == 0:
        # if screen not in distinct_nums:
        #     print(f"Got {screen} with buttons {buttons_pressed}")
        #     distinct_nums.add(screen)
        return [screen]

    results = []
    for op in ops:
        new_screen = process_op(screen, op)
        results.extend(determine_screens(ops, new_screen, presses_left - 1, buttons_pressed + [op]))

    return results


def main():
    raw_ops = None
    with open("input.txt") as f:
        raw_ops = parse_input(f.readline())

    results = []
    for presses_left in range(0, 4):
        results.extend(determine_screens(raw_ops, "0", presses_left, []))

    print(sum(set([int(r) for r in results])))


if __name__ == '__main__':
    main()

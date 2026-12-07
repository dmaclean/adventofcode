WILDCARD = "?"


def main():
    barcodes = []
    with open("input.txt") as f:
        barcodes = [line.strip() for line in f.readlines()]

    one_big_barcode = "".join(barcodes)
    print(process_barcode(one_big_barcode))


def process_barcode(barcode: str) -> int:
    for split_size in range(1, len(barcode) + 1):
        # Iterate through the barcode, splitting it into chunks of `split_size`
        #
        # The i-th index of each split will be compared against all others to see
        # if there is compatibility.
        # For example, if we have:
        # i0 = r, i1 = ?, i2 = r
        # we have compatibility because ? can be changed to r to give us {r, r, r}.
        # Conversely:
        # i0 = o, i1 = r, i2 = ?
        # cannot be compatible because i0 and i1 do not match.  This would mean we can
        # rule out this split size and move to the next.
        incompatible = False
        for idx in range(0, split_size):
            found_color = None
            for offset in range(idx, len(barcode), split_size):
                curr_color = barcode[offset]
                if not found_color and curr_color != WILDCARD:
                    found_color = curr_color
                    continue
                elif found_color and curr_color in [found_color, WILDCARD]:
                    # Compatible, keep checking
                    continue
                elif found_color:
                    # The current color is not the same as one we've already found.
                    # We need to bail out of this split size and try the next one
                    incompatible = True
                    break

            if incompatible:
                break

        if not incompatible:
            return split_size

    # Worst case
    return len(barcode)


if __name__ == '__main__':
    main()

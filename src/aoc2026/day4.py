def part1() -> None:
    print(
        sum(
            min(
                cycle_length
                for cycle_length in range(1, len(barcode) + 1)
                if all(
                    len(set(part) - {"?", None}) <= 1
                    for part in __import__("itertools").zip_longest(*[
                        barcode[i*cycle_length:(i+1)*cycle_length]
                        for i in range(0, (len(barcode) // cycle_length) + 1)
                    ])
                )
            )
            for barcode in open("data/day4/input.txt").read().splitlines()
        )
    )


def part2() -> None:
    print(
        sum(
            min(
                cycle_length
                for cycle_length in range(1, len(barcode) + 1)
                if all(
                    len(set(part) - {"?", None}) <= 1
                    for part in __import__("itertools").zip_longest(*[
                        barcode[i*cycle_length:(i+1)*cycle_length]
                        for i in range(0, (len(barcode) // cycle_length) + 1)
                    ])
                )
            )
            for barcode in [open("data/day4/input.txt").read().replace("\n", "")]
        )
    )


if __name__ == "__main__":
    part1()
    part2()
from itertools import zip_longest


def get_parts(s: str, n: int) -> list[str]:
    parts = [
        s[i*n:(i+1)*n]
        for i in range(0, (len(s) // n) + 1)
    ]
    return [p for p in parts if p]


def solve_barcode(barcode: str) -> int:
    for i in range(1, len(barcode)):
        parts = get_parts(barcode, i)
        match = True
        parts = list(zip_longest(*parts))  # transpose so each list is a "column"
        for part in parts:  # try to resolve
            part_chars = set(part) - {"?", None}  # None arises from the zip_longest
            if len(part_chars) > 1:
                match = False
                break

        if match:
            return i

    return len(barcode)
    

def part1() -> None:
    with open("data/day4/input.txt") as f:
        problems = f.read().splitlines()
    print(sum(solve_barcode(barcode) for barcode in problems))


def part2() -> None:
    with open("data/day4/input.txt") as f:
        barcode = "".join(l.strip() for l in f)
    print(solve_barcode(barcode))


if __name__ == "__main__":
    part1()
    part2()
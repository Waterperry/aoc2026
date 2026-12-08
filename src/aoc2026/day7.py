from itertools import product

import numpy as np

def part1() -> None:
    with open("data/day7/input.txt") as f:
        instructions = f.read().splitlines()

    positions: dict[str, np.ndarray] = {}
    futures: dict[str, tuple[str, np.ndarray | str]] = {}
    for inst in instructions:
        if "from" in inst:  # process relative positioning
            dst, _, pos, _, src = inst.split(" ")
            x, y = map(int, pos.replace("+", "").split(","))
            if src in positions:
                # resolve now
                positions[dst] = positions[src] + np.array([x, y])
            else:
                # resolve later
                futures[dst] = (src, np.array([x, y]))
        elif " at" in inst:  # process absolute positioning
            _id, *_, pos = inst.split(" ")
            x, y = map(int, pos.split(","))
            positions[_id] = np.array([x, y])
        elif "between" in inst:  # process double relative
            dst, *_, src1, _, src2 = inst.split(" ")
            if src1 in positions and src2 in positions:
                src1, src2 = positions[src1], positions[src2]
                positions[dst] = src1 + ((src2 - src1)/2).astype(int)
            else:
                futures[dst] = (src1, src2)
        else:
            raise StopIteration


    i = -1
    goal = "SHOVEL"
    while len(futures) > 0:
        i += 1
        if goal in positions:
            goal_x, goal_y = positions[goal]
            print(f"{goal}: {goal_x},{goal_y}")
            break
        for dst in futures.copy():
            src1, src2 = futures[dst]

            if src1 not in positions:
                continue
            if isinstance(src2, str) and src2 not in positions:
                continue

            # we can now resolve this future
            src1 = positions[src1]
            if isinstance(src2, str):
                src2 = positions[src2]
                positions[dst] = positions[dst] = src1 + ((src2 - src1)/2).astype(int)
            else:
                assert isinstance(src2, np.ndarray)
                positions[dst] = src1 + src2

            _ = futures.pop(dst)


def part2() -> None:
    with open("data/day7/input.txt") as f:
        instructions = f.read().splitlines()

    positions: dict[str, np.ndarray] = {}
    futures: list[tuple[str, str, np.ndarray | str]] = []
    for inst in instructions:
        if "from" in inst:  # process relative positioning
            dst, _, pos, _, src = inst.split(" ")
            x, y = map(int, pos.replace("+", "").split(","))
            if src in positions:
                # resolve now
                positions[dst] = positions[src] + np.array([x, y])
            else:
                # resolve later
                futures.append((dst, src, np.array([x, y])))
        elif " at" in inst:  # process absolute positioning
            _id, *_, pos = inst.split(" ")
            x, y = map(int, pos.split(","))
            positions[_id] = np.array([x, y])
        elif "between" in inst:  # process double relative
            dst, *_, src1, _, src2 = inst.split(" ")
            if src1 in positions and src2 in positions:
                src1, src2 = positions[src1], positions[src2]
                positions[dst] = src1 + ((src2 - src1)/2).astype(int)
            else:
                futures.append((dst, src1, src2))
        else:
            raise StopIteration


    n_iterations = -1
    goal = "X"
    while len(futures) > 0:
        n_iterations += 1
        if n_iterations > 20: break
        print(len(futures))
        if goal in positions:
            goal_x, goal_y = positions[goal]
            print(f"{goal}: {goal_x},{goal_y}")
            break
        to_remove = []
        for i, (dst, src1, src2) in enumerate(futures.copy()):
            if src1 not in positions:
                continue
            if isinstance(src2, str) and src2 not in positions:
                continue

            # we can now resolve this future
            src1 = positions[src1]
            if isinstance(src2, str):
                src2 = positions[src2]
                positions[dst] = positions[dst] = src1 + ((src2 - src1)/2).astype(int)
            else:
                assert isinstance(src2, np.ndarray)
                positions[dst] = src1 + src2
            to_remove.append(i)
        to_remove.sort(reverse=True)
        for i in to_remove:
            _ = futures.pop(i)


if __name__ == "__main__":
    part1()
    part2()

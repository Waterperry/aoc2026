from collections.abc import Iterator

import numpy as np
from numpy import typing as npt


def get_graph(instructions: list[str]) -> npt.NDArray[np.bool]:
    edges: list[tuple[int, int]] = []
    for inst in instructions:
        src, dsts = inst.split("-")
        for dst in dsts.split(","):
            src, dst = int(src), int(dst)
            edges.append((src, dst))

    max_idx = max(max(*edge) for edge in edges)
    graph: npt.NDArray[np.bool] = np.zeros((max_idx, max_idx), dtype=np.bool)

    for u, v in edges:
        # light idx starts at 1
        graph[u-1, v-1] = True
        graph[v-1, u-1] = True

    return graph


def generate_shell_positions(shell: int, grid_dim: int) -> Iterator[tuple[int, int]]:
    assert shell < grid_dim

    # first horizontal
    for i in range(shell, grid_dim):
        yield (shell, i)

    # last vertical
    for i in range(shell+1, grid_dim):
        yield (i, grid_dim-1-shell)

    # last horizontal
    for i in range(grid_dim-2, shell-1, -1):
        yield (grid_dim-1-shell, i)

    # first vertical (reversed)
    for i in range(grid_dim-2, shell, -1):
        yield (i, shell)


# 499
def part1() -> None:
    with open("data/day6/input.txt") as f:
        instrs = f.read().splitlines()

    graph = get_graph(instrs)
    while True:
        edge_counts = graph.sum(axis=1)
        mask = edge_counts == 4
        if mask.sum() == 1:
            print(np.argwhere(mask).squeeze() + 1)
            break
        # remove outer layer repeatedly until one light is at centre
        for i in np.argwhere(~mask).squeeze():
            graph[:, i] = False
            graph[i, :] = False


def calculate_border(top_left: int, graph: npt.NDArray[np.bool], edge_counts: npt.NDArray[np.int32]) -> ...:
    run = [top_left]
    while run[-1] != top_left or len(run) == 1:
        curr = run[-1]
        if curr == top_left and len(run) > 1:
            print([x+1 for x in run])
            break
        last = run[-2] if len(run) > 1 else None
        connected = {
            node
            for node in np.argwhere(graph[curr].squeeze()).squeeze().tolist()
            if edge_counts[node] != 4  # don't move into the centre of the grid
            and node != last
        }
        run.append(min(connected))
    return run[:-1]

def part2() -> None:
    fpath = "data/day6/input.txt"
    with open(fpath) as f:
        instrs = f.read().splitlines()

    graph = get_graph(instrs)
    example_coords: dict[int, npt.NDArray[np.int64]] = {
        1: np.array([11, 20]),
        2: np.array([10, 22]),
        3: np.array([12, 20]),
    }
    input_coords: dict[int, npt.NDArray[np.int64]] = {
        1: np.array([47, 30]),
        2: np.array([29, 59]),
        3: np.array([56, 35]),
    }

    # build the grid
    edge_counts = graph.sum(axis=1)
    grid = None
    shell = 0
    while True:
        top_left = min(np.argwhere(edge_counts == 2).squeeze()).item()
        run = calculate_border(top_left, graph, edge_counts)
        if grid is None:
            grid_dim = (len(run) // 4) + 1
            grid = np.zeros((grid_dim, grid_dim), dtype=np.int32) - 1
        else:
            grid_dim = grid.shape[0]
        # wrap around the outside of the shell
        positions = generate_shell_positions(shell, grid_dim)
        for elem, pos in zip(run, positions):
            grid[pos] = elem

        shell += 1  # move in one
        mask = edge_counts != 4 # rewire edges
        if (~mask).sum() == 1:
            grid[shell, shell] = np.argwhere(~mask.squeeze()).squeeze().item()
            break
        graph[mask, :] = False
        graph[:, mask] = False
        edge_counts = graph.sum(axis=1)

    def get_1_to_2() -> npt.NDArray[np.int64]:
        return np.argwhere(grid == 1) - np.argwhere(grid == 0)

    i = 0
    d = example_coords if "example" in fpath else input_coords
    while (get_1_to_2() != d[2] - d[1]).all():
        grid = np.rot90(grid)
        i += 1
        if i > 4:
            break

    i = 0
    grid = np.flip(grid)
    while (get_1_to_2() != example_coords[2] - example_coords[1]).all():
        grid = np.rot90(grid)
        i += 1
        if i > 4:
            break

    for row in grid:
        for col in row:
            print(f"{col:>5_} ", end="")
        print()

    print(f"\n{np.argwhere(grid == 2025)}")


if __name__ == "__main__":
    part1()
    part2()
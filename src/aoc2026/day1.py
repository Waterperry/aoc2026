def part1() -> None:
    print((lambda nums:(int(sorted(set(nums),key=lambda n:nums.count(n),reverse=True)[0])*int(sorted(set(nums),key=lambda n:nums.count(n),reverse=True)[1])*int(sorted(set(nums),key=lambda n:nums.count(n),reverse=True)[2])))(open("data/day1/input.txt").read().splitlines()))


def part2() -> None:
    print((lambda nums:(int(sorted(set(nums),key=lambda n:nums.count(n),reverse=True)[-3])*int(sorted(set(nums),key=lambda n:nums.count(n),reverse=True)[-1])*int(sorted(set(nums),key=lambda n:nums.count(n),reverse=True)[-2])))(open("data/day1/input.txt").read().splitlines()))


if __name__ == "__main__":
    part1()
    part2()

from sys import stdin, stdout, exit


def include_some_nums(arr: list) -> str:
    start, end, goal = arr

    return f"{len([N for N in range(max(start, goal), end + 1) if str(goal) in str(N)])}\n"  # Prune the search space when the starting value is smaller than the target


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: list = stdin.readline().strip().split()

        stdout.write(include_some_nums(list(map(int, line))))

    return 0


exit(main())

from sys import stdin as si, stdout as so


def main() -> int:
    n: int = int(si.readline())

    for goal in range(1, n + 1):
        so.write('  ' * (n - goal))

        for left in range(1, goal + 1, 1):
            so.write(f"{left} ")

        for right in range(goal - 1, 0, -1):
            so.write(f"{right} ")

        so.write('\n')

    return 0


exit(main())

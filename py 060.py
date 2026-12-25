from sys import stdin, stdout
from math import factorial


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        x: int = int(stdin.readline())
        stdout.write(f"{factorial(x)}\n")

    return 0


exit(main())

# First method - give it a range
from sys import stdin as si, stdout as so


def main() -> int:
    a, b = map(int, si.readline().split())

    so.write(f"{b - a + 200  if b - a < 0 else b - a}}\n")

    return 0


exit(main())


# Second method - modulo
from sys import stdin as si, stdout as so


def main() -> int:
    a, b = map(int, si.readline().split())

    so.write(f"{(b - a + 200) % 200}\n")

    return 0


exit(main())


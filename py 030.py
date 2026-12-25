# Method 1 Recursion
from sys import stdin as si, stdout as so, setrecursionlimit

setrecursionlimit(100000)


def reverse_loop(s: str) -> str:
    if int(s) < 10 or s == s[::-1]:
        return s
    return reverse_loop(str(int(s) + int(s[::-1])))


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        d: str = si.readline().strip()
        so.write(f"{reverse_loop(d)}\n")

    return 0


exit(main())

# Method 2 while loop
from sys import stdin as si, stdout as so


def reverse_loop(s: str) -> str:
    while s != s[::-1]:
        s = str(int(s) + int(s[::-1]))
    return s


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        d: str = si.readline().strip()
        so.write(f"{reverse_loop(d)}\n")

    return 0


exit(main())

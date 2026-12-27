from sys import stdin, stdout, exit


def include_some_nums(arr: list) -> str:
    x, y, m = arr

    return f"{pow(x, y, m)}\n"  # Python 3's built-in pow() function implements modular exponentiation using the fast exponentiation algorithm.


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: list = stdin.readline().strip().split()

        stdout.write(include_some_nums(list(map(int, line))))

    return 0


exit(main())

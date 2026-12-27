from sys import stdin, stdout, exit


def damaged_printer(n: str) -> str:
    a = b = ''

    for c in n:
        a += '3' if c == '4' else c  # 4 = 1 + 3
        b += '1' if c == '4' else '0'

    return f"{a} {b.lstrip('0')}\n"  # We don't need the leading zeros.


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: str = stdin.readline().strip()
        stdout.write(damaged_printer(line))

    return 0


exit(main())

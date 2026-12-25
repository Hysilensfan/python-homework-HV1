from sys import stdin as si, stdout as so


def main() -> int:
    y: int = int(si.readline())

    so.write(
        ("Wrong" if y <= 0
         else f"{y * 10.5}" if y <= 2
         else f"{21 + (y - 2) * 4}")
        + '\n')

    return 0


exit(main())

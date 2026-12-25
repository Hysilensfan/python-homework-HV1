from sys import stdin as si, stdout as so


def main() -> int:
    string: str = si.readline().strip()

    so.write(f"{string[::-1].lstrip('0')}\n")

    return 0


exit(main())

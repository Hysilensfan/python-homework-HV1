from sys import stdin as si, stdout as so


def main() -> int:
    string: str = si.readline().strip()

    so.write(f"[{string}]\n")

    return 0


exit(main())

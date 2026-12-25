from sys import stdin as si, stdout as so


def main() -> int:
    string: str = si.readline().strip()

    so.write(
        (f"{string}way" if string[0] in "aeiou" else f"{string[1:]}{string[0]}ay")
        + '\n'
    )

    return 0


exit(main())

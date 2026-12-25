from sys import stdin as si, stdout as so


def main() -> int:
    string: str = si.readline().strip()

    so.write(
        (f"{string[:-3]}" if string[0] in "aeiou" and string[-3:] == "way" else f"{string[-3] + string[:-3]}")
        + '\n'
    )

    return 0


exit(main())

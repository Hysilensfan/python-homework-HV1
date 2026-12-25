from sys import stdin as si, stdout as so


def main() -> int:
    s: str = si.readline().strip().upper()
    palindrome: str = s[::-1]

    so.write(
        (s if s == palindrome else palindrome + s)
        + '\n'
    )

    return 0


exit(main())

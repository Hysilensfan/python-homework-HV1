from sys import stdin as si, stdout as so


def main() -> int:
    num: int = int(si.readline())

    so.write(
        (' '.join(map(str, (num // 100, num % 100 // 10, num % 10)))
         if 1 <= num <= 999 else "Wrong"
         )
        + '\n')
    """
    hint:
    123 // 100 = 1
    123 % 100=23, 23 // 10 = 2
    123 % 10 = 3
    """

    return 0


exit(main())

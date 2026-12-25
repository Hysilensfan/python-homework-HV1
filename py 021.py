from sys import stdin as si, stdout as so


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        a_1, a_2 = [int(si.readline(), 2) for _ in range(2)]
        so.write(f"{(a_1 ^ a_2).bit_count()}\n")
        # Python 3.10 supports int.bit_count() to count the number of 1s in an integer's binary representation.

    return 0


exit(main())

from sys import stdin as si, stdout as so


def main() -> int:
    n: int = int(si.readline())

    for i in range(1, n + 1, 1):  # Start: 1; End: n; Step: 1
        for j in range(1, i + 1, 1):  # Start: 1; End: i; Step: 1
            so.write(f"{j} ")
        so.write('\n')
    so.write('\n')

    for i in range(n, 0, -1):  # Start: n + 1; End: -1; Step: -1
        for j in range(1, i + 1, 1):  # Start: 1; End: i; Step: 1
            so.write(f"{j} ")
        so.write('\n')
    so.write('\n')

    for i in range(1, n + 1, 1):  # Start: 1; End: n; Step: 1
        for j in range(n, i - 1, -1):  # Start: n; End: i - 2; Step: -1
            so.write(f"{j} ")
        so.write('\n')
    so.write('\n')

    for i in range(1, n + 1, 1):  # Start: 1; End: n; Step: 1
        so.write('  ' * (n - i))

        for j in range(1, i + 1, 1):  # Start: 1; End: i; Step: 1
            so.write(f"{j} ")
        so.write('\n')
    so.write('\n')

    return 0


exit(main())

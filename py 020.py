from sys import stdin as si, stdout as so


def digit_sum(n: str) -> int:
    tot: int = int(n[0])
    idx: int = 0

    for char in n[1:]:
        tot = tot - int(char) if idx else tot + int(char)
        idx = 0 if idx else 1

    return tot


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        string: str = si.readline().strip()
        so.write(f"{digit_sum(string)}\n")

    return 0


exit(main())

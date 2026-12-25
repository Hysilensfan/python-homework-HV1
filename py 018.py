from sys import stdin as si, stdout as so


def digit_sum(n: str) -> int:
    tot: int = 0
    
    for char in n:
        tot += int(char)
    
    return tot


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        string: str = si.readline().strip()
        so.write(f"{digit_sum(string)}\n")

    return 0


exit(main())

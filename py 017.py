from sys import stdin as si, stdout as so


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        s: int = int(si.readline())
        so.write(f"{'Y' if is_prime(s) else 'N'}\n")

    return 0


exit(main())

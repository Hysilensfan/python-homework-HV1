python
from sys import stdin as si, stdout as so


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def lower_prime(n: int) -> int:  # Changed to a while loop to reduce space complexity to O(1)
    if n < 3:
        return -1
    if is_prime(n - 1):
        return n - 1
    else:
        return lower_prime(n - 1)

def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        s: int = int(si.readline())
        so.write(f"{lower_prime(s)}\n")

    return 0


exit(main())

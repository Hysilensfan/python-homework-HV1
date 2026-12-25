# First method - writen by self
from sys import stdin, stdout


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
        s: int = int(stdin.readline())
        stdout.write(f"{'Y' if is_prime(s) else 'N'}\n")

    return 0


exit(main())

# Second method - import sympy python library
import sympy import isprime


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        s: int = int(stdin.readline())
        stdout.write(f"{'Y' if is_prime(s) else 'N'}\n")

    return 0


exit(main())

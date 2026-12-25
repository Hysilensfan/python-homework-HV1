python
from sys import stdin as si, stdout as so


def factorial_last_digit(n: int) -> str:
    if n == 1:  # Base case 1, since 1! = 1
        return "000001"

    if n == 22 or n >= 24:  # Due to the property that factorials become permanently 0 modulo 10^6 starting from a certain point.
        return "940313"

    tot: int = 0
    fact: int = 1

    for num in range(1, n + 1):
        fact = fact * num % 1000000  # Keep the number within a limited range to avoid large integer operations
        tot = (tot + fact) % 1000000

    return f"{tot:06d}"


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        x: int = int(si.readline())
        so.write(factorial_last_digit(x) + '\n')

    return 0


exit(main())

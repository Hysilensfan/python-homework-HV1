# First method - burp force
from sys import stdin, stdout
from math import factorial

sys.set_int_max_str_digits(0)

def factorial_last_digit(n: int) -> str:
    return f"{str(factorial(n)).rstrip()[-1]}\n"


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        x: int = int(stdin.readline())
        stdout.write(factorial_last_digit(x) + '\n')

    return 0


exit(main())

# Second method - Utilizing mathematical properties

small: tuple[int, ...] = (1, 1, 2, 6, 4)
circle: tuple[int, ...] = (6, 2, 4, 8)  # The last digits of positive integer powers of 2 follow a repeating cycle.


def factorial_last_digit(n: int) -> str:
    result: int = 1

    while n >= 5:  # Enter the loop only when n is at least 5.
        q: int = n // 5  # Assume n is a multiple of 5 and let n = 5q + r.
        r: int = n % 5
        result = result * small[r] * circle[q % 4] % 10

        n = q

    return str(result * small[n] % 10)


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        x: int = int(stdin.readline())
        stdout.write(factorial_last_digit(x) + '\n')

    return 0


exit(main())

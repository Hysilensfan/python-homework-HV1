from sys import stdin, stdout, exit


def greedy_multiplication(n: int) -> str:
    value: int = 9
    greedy_choices: list = []

    while value > 1:
        while n % value == 0:
            n /= value
            greedy_choices.append(value)

        value -= 1

    return f"{''.join(map(str, greedy_choices[::-1]))}\n" if n == 1 else "-1\n"
    """
    The earlier a candidate joins, the larger the number.

    Example:
    216

    216 ÷ 9 = 24
    24 ÷ 8 = 3
    3 ÷ 3 = 0

    The candidate:
    (9, 3, 8)

    reversed:
    (3, 8, 9)
    
    """


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: int = int(stdin.readline())
        stdout.write(greedy_multiplication(line))

    return 0


exit(main())

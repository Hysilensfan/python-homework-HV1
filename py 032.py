from sys import stdin, stdout

weight: tuple = (2, 1) * 8


def credit_card(s: str) -> str:
    if len(s) != 16 or not all(char.isdigit() for char in s):  # Return 'F' immediately if invalid
        return 'F\n'

    total: int = sum(
        sum(
            map(int, str(int(char) * wei))
        ) for char, wei in zip(s, weight)
    )

    return 'T\n' if total % 10 == 0 else 'F\n'


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        string: str = stdin.readline().strip()
        stdout.write(credit_card(string))

    return 0


exit(main())

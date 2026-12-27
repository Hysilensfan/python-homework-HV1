from sys import stdin, stdout, exit


def biggest_second_biggest_number(numbers: list[int]) -> str:
    return f"{' '.join(map(str, sorted(numbers, key = lambda x: -x)[:2]))}\n"


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: str = stdin.readline().strip()
        stdout.write(biggest_second_biggest_number(list(map(int, line.split()))))

    return 0


exit(main())

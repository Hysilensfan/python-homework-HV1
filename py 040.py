from sys import stdin, stdout, exit


def statistics(s: str) -> str:
    total: int = 0
    o: int = 1

    for c in s:
        if c == 'O':
            total += o
            o += 1
        else:
            o = 1  # Reset deserve score.

    return f"{total}\n"


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: str = stdin.readline().strip()
        stdout.write(statistics(line))

    return 0


exit(main())

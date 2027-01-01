from sys import stdin, stdout, exit
from collections import Counter


records: list[str] = []  # Store all recorded data

def friends_classify() -> str:
    processed: list[tuple[str, int]] = sorted(Counter(records).items())

    return '\n'.join(f"{name} {row}" for name, row in processed)

def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: str = stdin.readline().strip().split()[0]  # Only add the first entry (the nationality corresponding to each person)
        records.append(line)

    stdout.write(f"{friends_classify()}\n")

    return 0


exit(main())

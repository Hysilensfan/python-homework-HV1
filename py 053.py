from sys import stdin, stdout, exit
from collections import Counter


except_num: list[str] = [str(n) for n in range(0, 10)]

def digits_count(num: int) -> str:
    counts: Counter = Counter(''.join(map(str, range(1, num + 1))))

    return ' '.join(map(str, [counts[char] for char in except_num]))

def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        n: int = int(stdin.readline())

        stdout.write(f"{digits_count(n)}\n")

    return 0


exit(main())

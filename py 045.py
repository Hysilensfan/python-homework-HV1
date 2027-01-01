from sys import stdin, stdout, exit


def regularity_string(s1: str, s2: str) -> str:
    a: int = 0  # Both the value and position are the same.
    b: int = 0  # Only the value is the same, but the position is different.

    for i in range(len(s1)):
        for j in range(len(s2)):
            if s1[i] == s2[j]:
                if i == j:  # The corresponding positions are the same.
                    a += 1
                else:
                    b += 1

    return f"{a}A{b}B"


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: str = stdin.readline().strip().split(", ")

        stdout.write(f"{regularity_string(*line)}\n")

    return 0


exit(main())

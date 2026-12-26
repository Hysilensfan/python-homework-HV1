from sys import stdin, stdout, exit


def main() -> int:
    for line in stdin:  # Keep reading input until EOF is reached
        line: list = list(map(int, line.strip().split()))
        stdout.write(f"{line[0] * 4 + line[1] * 6}\n")

    return 0


exit(main())

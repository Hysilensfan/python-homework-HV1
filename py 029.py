from sys import stdin, stdout, exit


def weight_sum(arr: list) -> str:
    return f"{4 * arr[0] + 6 * arr[1]}\n"


def main() -> int
    for line in stdin:  # Keep reading input until EOF is reached.
        stdout.write(weight_sum(list(map(int, line.strip().split()))))

    return 0


exit(main())

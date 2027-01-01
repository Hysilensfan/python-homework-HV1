from sys import stdin, stdout, exit


def digit_sum(n: int) -> int:
    return sum(int(char) for char in str(n))


def carry_processes(d1: int, d2: int) -> str:
    carries: int = (digit_sum(d1) + digit_sum(d2) - digit_sum(d1 + d2)) // 9  # In decimal addition, the sum of the digits before addition is always greater than the sum of the digits after addition by a multiple of 9.

    if carries > 1:
        return f"{carries} carry operations."

    elif carries == 1:
        return f"{carries} carry operation."

    return "No carry operation."


def main() -> int:
    for line in stdin:
        line: str = line.strip()

        if line == "0 0":
            break

        stdout.write(f"{carry_processes(*map(int, line.split()))}\n")

    return 0


exit(main())

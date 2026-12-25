from sys import stdin as si, stdout as so


def pi_approximation(d: int) -> float:
    value: int = 3
    x: int = 2
    operator_decide: bool = True

    if d > 1:
        for _ in range(d - 1):
            plus: int = x * (x + 1) * (x + 2)
            value: float = value + 4 / plus if operator_decide else value - 4 / plus

            x += 2
            operator_decide = not operator_decide

    return value


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        n: int = int(si.readline())

        so.write(f"{pi_approximation(n)}\n")

    return 0


exit(main())

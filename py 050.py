from sys import stdin, stdout, exit
from collections.abc import Iterable


def vector_inner_product(vector1: Iterable[int], vector2: Iterable[int]) -> str:
    return f"{sum(n1 * n2 for n1, n2 in zip(vector1, vector2))}"


def main() -> int:
    line_arr: list[map] = [map(int, stdin.readline().strip().split()) for _ in range(2)]

    stdout.write(f"{vector_inner_product(*line_arr)}\n")

    return 0


exit(main())

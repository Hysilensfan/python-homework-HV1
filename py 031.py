from sys import stdin, stdout


def string_and(arr: list) -> str:
    if not arr[0].isdisjoint(arr[1]):
        return "N\n"
    
    and_result: set = arr[0] & arr[1]  # You can also use set.intersection() to solve it.
    """
    AND operation: Get the intersection of two sets.

    Example:
    "banana" AND "naan"
          bna
    AND)   na
    ____________
           na

    sorted([Iterable], key=[key])
    When sorting strings, the default behavior is to sort characters
    in ascending order based on their Unicode values.

    """
    return f"{''.join(sorted(and_result))}\n"


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        arr: list = [set(stdin.readline().strip()) for _ in range(2)]
        stdout.write(string_and(arr))

    return 0


exit(main())

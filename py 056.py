from sys import stdin, stdout
from collections import Counter


def string_and_ct_times(arr: list) -> str:
    if not all(arr):  # Handle empty strings
        return '\n'

    and_dict: Counter = Counter(arr[0]) & Counter(arr[1])  # Perform an AND operation on the two results

    """
    1. collections.Counter
    This class counts the frequency of each character individually.
    It returns a Counter object, which allows values to be accessed through Key-Value lookups.

    2. collections.Counter.elements()
    Returns an iterator in which each element is repeated as many times as its count specifies.
    Elements are returned in the order they were first encountered.
    If an element has a count less than 1, elements() will ignore it.

    """

    return f"{''.join(sorted(and_dict.elements()))}\n"


def main() -> int:
    record: list = []

    for line in stdin:
        line: str = line.strip()
        record.append(line)

        if len(record) == 2:  # Process every two input lines
            stdout.write(string_and_ct_times(record))
            record.clear()  # Clear the stored data

    return 0


exit(main())

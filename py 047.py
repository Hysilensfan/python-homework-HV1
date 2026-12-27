from sys import stdin, stdout, exit
from collections import defaultdict

query_table: dict[str, int] = {  # Greedy approach for each key
    'A': 1, 'B': 10, 'C': 19, 'D': 28, 'E': 37,
    'F': 46, 'G': 55, 'H': 64, 'I': 39, 'J': 73,
    'K': 82, 'L': 2, 'M': 11, 'N': 20, 'O': 48,
    'P': 29, 'Q': 38, 'R': 47, 'S': 56, 'T': 65,
    'U': 74, 'V': 83, 'W': 21, 'X': 3, 'Y': 12,
    'Z': 30,
}

weight: tuple[int, ...] = (8, 7, 6, 5, 4, 3, 2, 1, 1)
lookup: defaultdict[int, list[str]] = defaultdict(list)  # defaultdict automatically creates an empty default value of the specified data type, which is an empty list here

for key, value in query_table.items():  # Group letters into sets based on the remainders of their weighted values
    lookup[value % 10].append(key)


def roc_id_card_fst_char(data: str) -> str:
    total: int = sum(int(c) * w for c, w in zip(data, weight))

    return f"{''.join(lookup[(-total) % 10])}\n"


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: str = stdin.readline().strip()

        stdout.write(roc_id_card_fst_char(line))

    return 0


"""
 (query_table[key] + total) MOD 10 = 0
Distributive property: query_table[key] MOD 10 + total MOD 10 = 0
Rearranging the equation gives: query_table[key] MOD 10 = (-total) MOD 10

Reduce the original 26 lookups to a single dictionary lookup.

Example:
 "123456789"

After multiplying each digit by its corresponding weight and summing the products, the result is 129.
For -129 MOD 10, round down toward -inf to get 13 ... 1

    defaultdict(
        <class 'list'>,
        {
            1: ['A', 'M', 'W'], 0: ['B', 'N', 'Z'], 9: ['C', 'I', 'P'], 8: ['D', 'O', 'Q'], 7: ['E', 'R'],
            6: ['F', 'S'], 5: ['G', 'T'], 4: ['H', 'U'], 3: ['J', 'V', 'X'], 2: ['K', 'L', 'Y']
        }
    )

Retrieve ['A', 'M', 'W']

"""
exit(main())

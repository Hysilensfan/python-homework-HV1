from sys import stdin, stdout, exit
from re import Pattern, compile

query_table: dict[str, int] = {  # Use precomputed results directly (e.g., 'A' corresponds to 1 * 0 + 0 * 9)
    'A': 1, 'B': 10, 'C': 19, 'D': 28, 'E': 37,
    'F': 46, 'G': 55, 'H': 64, 'I': 39, 'J': 73,
    'K': 82, 'L': 2, 'M': 11, 'N': 20, 'O': 48,
    'P': 29, 'Q': 38, 'R': 47, 'S': 56, 'T': 65,
    'U': 74, 'V': 83, 'W': 21, 'X': 3, 'Y': 12,
    'Z': 30,
}

weight: tuple[int, ...] = (8, 7, 6, 5, 4, 3, 2, 1, 1)
pattern: Pattern[str] = compile(r"[A-Z]\d{9}")  # One uppercase letter followed by 9 digits


def roc_id_card(data: str) -> str:
    result: int = sum(
        int(v) * w for v, w in zip(data[1:], weight)
    ) + query_table[data[0]]

    return f"1\n" if result % 10 == 0 else f"0\n"


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line: str = stdin.readline().strip()

        if not pattern.fullmatch(line) or line[1] not in "12":  # Pattern.fullmatch() checks the entire string
            stdout.write("0\n")
            continue  # Skip this test case

        stdout.write(roc_id_card(line))

    return 0


exit(main())

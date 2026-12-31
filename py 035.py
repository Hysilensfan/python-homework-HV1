from sys import stdin, stdout, exit
from collections import Counter
from collections.abc import Iterable
from itertools import combinations

hand_type_score: dict[str, int] = {  # Hand types and their corresponding scores
    word: num for word, num in zip(("同花順", "四條", "葫蘆", "順子", "三條", "兩對", "一對", "雜牌"), range(7, -1, -1))
}

rank_multiplicity: dict[tuple[int, ...], str] = {  # Corresponding mathematical structure
    (1, 4): "四條",
    (2, 3): "葫蘆",
    (1, 1, 3): "三條",
    (1, 2, 2): "兩對",
    (1, 1, 1, 2): "一對",
}


def identify_hand(cards: tuple[int, ...]) -> str:
    ranks: list[int] = [(num - 1) % 13 + 1 for num in cards]  # Get the corresponding card ranks
    ranks_counts: tuple[int, ...] = tuple(sorted(Counter(ranks).values()))  # Integer partition

    if ranks_counts in rank_multiplicity:
        return rank_multiplicity[ranks_counts]  # Look up the table

    if len(set(ranks)) == 5 and max(ranks) - min(ranks) == 4 or set(ranks) == {1, 10, 11, 12, 13}:
        return "同花順" if (max(cards) - 1) // 13 == (
                min(cards) - 1) // 13 else "順子"  # Check whether the suits match. Since we have already checked the sequence, we can directly compare (max(cards) - 1) // 13 == (min(cards) - 1) // 13.

    return "雜牌"


def texas_hold_em(sections: Iterable[tuple[int, ...]]) -> str:
    score: int = max(
        hand_type_score[identify_hand(cards)]
        for cards in sections
    )

    return f"{score}\n"


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        cards: map = map(int, stdin.readline().strip().split())

        stdout.write(texas_hold_em(combinations(cards, 5)))

    return 0


exit(main())

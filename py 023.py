python
from sys import stdin as si, stdout as so


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        s: str = si.readline().strip()
        palindrome: str = s[::-1]
        s_r_space: str = s.replace(' ', '')
        palindrome_r_space: str = s_r_space[::-1]
        
        # The first check validates the original string, while the second check validates the string after removing spaces.
        so.write(
            ('Y' if s == palindrome or s_r_space == palindrome_r_space else 'N')
            + '\n'
        )

    return 0


exit(main())

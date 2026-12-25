python
from sys import stdin as si, stdout as so


def main() -> int:
    string: str = si.readline().strip()
    flag: str = "False\n"

    for char in string:  # Iterate through the string and check each character.
        if char in "aeiou":
            flag = "True\n"
            break

    so.write(flag)

    return 0


exit(main())

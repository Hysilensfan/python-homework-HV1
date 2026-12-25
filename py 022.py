from sys import stdin as si, stdout as so


def caesar_encryption(plaintext: str, shift: int) -> None:
    for character in plaintext:
        so.write(
            chr((ord(character) - 65 + shift) % 26 + 65)
        )

    so.write('\n')


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        line: list = si.readline().strip().split()
        caesar_encryption(line[0], int(line[1]))

    return 0


exit(main())

from sys import stdin as si, stdout as so


def main() -> int:
    lion: int = 0

    for _ in range(9):
        lion += si.readline().strip() == "Lion"

    so.write(
        ("Lion" if lion > 4 else "Tiger")
        + '\n'
    )

    return 0


exit(main())

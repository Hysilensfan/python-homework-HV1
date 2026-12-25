from sys import stdin as si, stdout as so


def main() -> int:
    y: int = int(si.readline())
    
    so.write(
        ("a leap year" if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0) else "a normal year")
        + '\n'
    )
    
    return 0


exit(main())

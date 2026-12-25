# Method first
from sys import stdin as si, stdout as so


def main() -> int:
    r: float = float(si.readline())
    pi: float = 3.14
    
    if r > 0:
        so.write(f"{r ** 2 * pi} {r * 2 * pi}\n")
    else:
        so.write("Wrong\n")
        
    return 0


exit(main())

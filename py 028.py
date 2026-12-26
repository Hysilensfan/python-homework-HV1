# First method - Burp force
def happy(s: int) -> bool:
    n: set = set()
    
    while s != 1:
        if s in n:
            break
            
        n.add(s)
        t: int = 0
        
        for e in range(len(str(s))):  # Digit sum.
            t += int(str(s)[e]) ** 2
            
        s: int = t
    else:
        return True
    
    return False


for i in range(int(input())):
    print('T' if happy(int(input())) else 'F')

# Second method
from sys import stdin, stdout, exit


def happy_number(d: int) -> str:
    record: set = {d}  # A set provides O(1) lookup

    while d != 1 and d != 4:  # Set the condition based on mathematical properties
        tot: int = 0

        while d:
            d, r = divmod(d, 10)
            tot += r ** 2  # Add the square of each digit
        """
        Digit sum operating:
        123 = 100 + 20 + 3

        * 123 MOD 10 = 12 ... 3
        * 12 MOD 10 = 1 ... 2
        * 1 MOD 10 = 0 ... 1

        """

        d = tot
        record.add(tot)

    return 'T\n' if d == 1 else 'F\n'


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        num: int = int(stdin.readline())
        stdout.write(happy_number(num))

    return 0


exit(main())

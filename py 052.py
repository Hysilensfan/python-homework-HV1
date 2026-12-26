from sys import stdin, stdout


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    
    return True


def goldbach_guesses(d: int) -> int:
    if d > 4:
        tot: int = 0

        for i in range(2, int(d / 2) + 1):  # Halve the search range (e.g., instead of checking numbers from 1 to 12 inclusive, reduce the range to 2, 3, 4, 5, and 6).
            if is_prime(i) and is_prime(d - i):  # Check the candidate range
                tot += 1

        return tot
    return 1

def main() -> int:
    string: str = stdin.readline().strip()

    while string != '0':
        stdout.write(f"{goldbach_guesses(int(string))}\n")
        string = si.readline().strip()

    return 0


exit(main())

from sys import stdin as si, stdout as so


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

        for i in range(2, int(d / 2) + 1):
            if is_prime(i) and is_prime(d - i):
                tot += 1

        return tot
    return 1

def main() -> int:
    string: str = si.readline().strip()

    while string != '0':
        so.write(f"{goldbach_guesses(int(string))}\n")
        string = si.readline().strip()

    return 0


exit(main())


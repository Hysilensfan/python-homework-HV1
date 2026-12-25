from sys import stdin, stdout


is_prime = lambda s:s > 1 and all(s % i != 0 for i in range(2, int(s**0.5) + 1))

def decrease_found_primenum(n: int) -> int:
    return n - 1 if is_prime(n - 1) else decrease_found_primenum(n - 1)


def main() -> int:
    times: int = int(input())

    for _ in range(times):
        num: int = int(stdin.readline())
        stdout.write(f"{decrease_found_primenum(num)}\n")

    return 0


exit(main())

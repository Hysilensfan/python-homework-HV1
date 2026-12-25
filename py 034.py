from sys import stdin, stdout


def mutual_friend(unique_arr: list) -> str:
    return f"{len(unique_arr[0] & unique_arr[1])}\n"  # AND operation.


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        line_arr: list = [set(map(int, stdin.readline().strip().split()[1:])) for _ in range(2)]
        stdout.write(mutual_friend(line_arr))

    return 0


exit(main())

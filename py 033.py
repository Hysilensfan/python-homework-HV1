from sys import stdin, stdout


def elevator_spends(d: int, arr: list) -> str:
    up, down = 20, 10

    if d == len(list(arr)):
        tot: int = 0
        seed: int = arr[0]

        for num in arr[1:]:
            tot += abs(seed - num) * (up if seed < num else down)
            seed = num

        return f"{tot}\n"

    return f"The data number does not valid.\n"


def main() -> int:
    times: int = int(stdin.readline())

    for _ in range(times):
        floors: int = int(stdin.readline())
        floor_arr: list = list(map(int, stdin.readline().split(',')))

        stdout.write(elevator_spends(floors, floor_arr))

    return 0


exit(main())

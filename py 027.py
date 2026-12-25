# First method - emumerate
from sys import stdin, stdout

def paper_scissor_stone(p1: str, p2: str) -> None:
    r: int = 2
    
    if p1 == s2:
        r = '0'
    elif (p1, p2) in [("O","Y"),("Y","P"),("P","O")]:
        r = '1'

    return r


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        line: list = stdin.readline().strip().split(',')
        stdout(paper_scissor_stone(*line))

    return 0


exit(main())

# Second method - Hash table
query_table: dict = {
    'O': 'Y',
    'Y': 'P',
    'P': 'O'
}


def paper_scissor_stone(p1: str, p2: str) -> str:
    result: str = ''

    if p1 == p2:
        result = '0'
    elif query_table[p1] == p2:
        result = '1'
    elif query_table[p2] == p1:
        result = '2'

    return f"{result}\n"


def main() -> int:
    times: int = int(si.readline())

    for _ in range(times):
        line: list = stdin.readline().strip().split(',')
        stdout.write(paper_scissor_stone(*line))

    return 0


exit(main())

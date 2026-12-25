from sys import stdin as si, stdout as so


def main() -> int:
    a, b, c = map(int, si.readline().split())
    """
    Line 5 equals below code:
    a, b, c = input().split()
    a: int = int(a)
    b: int = int(b)
    c: int = int(c)
    
    """
    expression_result: int = b ** 2 - 4 * a * c  # a^2 - 4ac

    # x = (-b \pm \sqrt(expression_result}) / (2 \times a)
    if expression_result > 0:
        result: tuple = ((-b + expression_result ** 0.5) / (2 * a), (-b - expression_result ** 0.5) / (2 * a))
        so.write(' '.join(map(str, sorted(result))))  # Sort the results in ascending order
    
    # x = -b / (2 \times a)
    elif expression_result == 0:
        so.write(f"DR={-b / (2 * a)}")
    elif expression_result < 0:
        so.write("NoSolution")

    so.write('\n')

    return 0


exit(main())

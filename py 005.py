python
from sys import stdin as si, stdout as so


def main() -> int:
    second: int = int(si.readline())  # Total number of seconds at the beginning

    days, hours = divmod(second, 86400)  # Divide the total seconds by 86400 (60 seconds × 60 minutes × 24 hours)
    hours, remainder = divmod(hours, 3600)  # Divide the remaining seconds by 3600 (60 seconds × 60 minutes)
    minutes, seconds = divmod(remainder, 60)  # Divide the remaining seconds by 60

    so.write(
        f"{days}D{hours}H{minutes}M{seconds}S\n"
    )

    return 0
"""
Taking Case 2 (3651) as an example:

First, divide by the number of seconds in a day (86400).
3651 ÷ 86400 = 0 ... 3651

Result: 0 days

Next, divide by the number of seconds in an hour (3600).
3651 ÷ 3600 = 1 ... 51

Result: 1 hour

Then, divide by the number of seconds in a minute (60).
51 ÷ 60 = 0 ... 51

Result: 0 minutes and 51 seconds

Result for Case 2: 0D1H0M51S

"""


exit(main())

# noqa
# !/usr/bin/env python3
import sys
print("=== Player Score Analytics ===")
i = len(sys.argv)

if i == 1:
    print("No scores provided. Usage: python3 \
ft_score_analytics.py <score1> <score2> ...")
if i > 1:
    power_list = []
    for a in range(1, i):
        try:
            power = int(sys.argv[a])
            power_list.append(power)
        except ValueError:
            print(f"Wrong score: '{sys.argv[a]}' is not a number try again")
            exit()
    print(f"Scores processed: {power_list}")
    print(f"Total players: {i - 1}")
    print(f"Total score: {sum(power_list)}")
    print(f"Average score: {(sum(power_list)/(i - 1))}")
    print(f"High score: {max(power_list)}")
    print(f"Low score: {min(power_list)}")
    print(f"Score range: {(max(power_list) - min(power_list))}\n")

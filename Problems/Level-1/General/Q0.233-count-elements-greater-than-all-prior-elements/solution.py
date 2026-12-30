"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

import sys

data=sys.stdin.read().split()
if data:
    n=int(data[0])
    arr=list(map(int,data[1:1+n]))

    max_so_far=arr[0]
    count=1

    for x in arr[1:]:
        if x > max_so_far:
            count+=1
            max_so_far=x
    print(count)

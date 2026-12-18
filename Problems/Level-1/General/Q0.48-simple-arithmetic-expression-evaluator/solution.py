"""
Problem: Q0.48 - Simple Arithmetic Expression Evaluator
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

a,op,b=input().split()
a,b=int(a),int(b)
print(a+b if op == "+"else a-b if op == "-"else a*b if op == "*"else a // b)

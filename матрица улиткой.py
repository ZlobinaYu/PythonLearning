# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 17:53:32 2025

@author: yuliya.zlobina
"""

n =int(input())
i = 0
j = -1
max_j = n - 1
max_i = n - 1
min_j = 0
min_i = 1
count = 1

mtrx = [[0 for j in range(n)]for i in range(n)]

while True:
    while j < max_j:
        j += 1
        mtrx[i][j] = count
        count += 1
    max_j -= 1
    while i < max_i:
        i += 1
        mtrx [i][j] = count
        count += 1
    max_i -= 1
    while j > min_j:
        j -= 1
        mtrx [i][j] = count
        count += 1
    min_j += 1
    while i > min_i:
        i -= 1
        mtrx[i][j] = count
        count += 1
    min_i +=1
    if count > n * n:
        break

for i in range(n):
    for j in range(n):
        print(mtrx[i][j], end = ' ')
    print()
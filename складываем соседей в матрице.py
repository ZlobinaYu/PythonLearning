# -*- coding: utf-8 -*-
"""
Created on Wed Oct 22 10:42:24 2025

@author: yuliya.zlobina
"""

matrix = []

while True:
    a = input().split()
    if a == ['end']:
        break
    matrix.append(a)
    
n = len(matrix)
m = len(matrix[0])

for i in range(n):
    for j in range(m):
        x = (
            int(matrix[i][(j - 1) % m]) +
            int(matrix[i][(j + 1) % m]) +
            int(matrix[(i - 1) % n][j]) +
            int(matrix[(i + 1) % n][j])
            )
        print(x, end = ' ')
    print()
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 22 10:25:37 2025

@author: yuliya.zlobina
"""

n = int(input())
cnt = 0
i = 1

while cnt < n:
    for j in range(i):
        if cnt == n:
            break
        print(i, end = ' ')
        cnt += 1
    i += 1
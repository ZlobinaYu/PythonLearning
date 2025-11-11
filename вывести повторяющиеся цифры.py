# -*- coding: utf-8 -*-
"""
Created on Thu Oct 16 12:33:42 2025

@author: yuliya.zlobina
"""

s = [int(i) for i in input().split()]

s.sort()
n = []

for x in range(len(s) - 1):
    if s[x] == s[x + 1] and (not n or n[-1] != s[x]):
        n.append(s[x])
        
print(*n)
        
        
        
    



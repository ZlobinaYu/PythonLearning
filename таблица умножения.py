# -*- coding: utf-8 -*-
"""
Created on Wed Oct 15 10:06:28 2025

@author: yuliya.zlobina
"""

a, b, c, d = (int(input()) for x in range(4))

for i in range (c, d + 1):
    print('\t' + str (i), end = '')    
print()
    
for i in range (a, b + 1):
    print (i, end = '\t')
    for j in range(c, d + 1):
        print(i * j, end = '\t')
    print()
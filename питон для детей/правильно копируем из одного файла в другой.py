# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 16:32:54 2025

@author: yuliya.zlobina
"""

source = 'C:\\Users\\yuliya.zlobina\\Documents\\разное\\питон\\питон для детей\\Test.txt'
destination = 'C:\\Users\\yuliya.zlobina\\Documents\\разное\\питон\\питон для детей\\Test2.txt'

with open(source, 'r', encoding='utf-8') as f1:
    content = f1.read()

with open(destination, 'w', encoding='utf-8') as f2:
    f2.write(content)
    
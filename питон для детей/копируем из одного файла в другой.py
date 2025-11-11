# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 13:27:07 2025

@author: yuliya.zlobina
"""

test_file = open('C:\\Users\\yuliya.zlobina\\Documents\\разное\\питон\\питон для детей\\Test.txt','r', encoding='utf-8')
text1 = test_file.read()
test_file.close()
text2 = open('C:\\Users\\yuliya.zlobina\\Documents\\разное\\питон\\питон для детей\\Test2.txt', 'w', encoding='utf-8')
text2.write(text1)
text2.close()


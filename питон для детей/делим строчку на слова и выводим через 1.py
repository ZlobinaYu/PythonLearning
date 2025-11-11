# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 12:09:31 2025

@author: yuliya.zlobina
"""

text = "этот если способ вы плохо это подходит читаете для что-то шифрования пошло важных не сообщений так"
words = text.split()
print(*words[::2])

for i in range(0,len(words),2):
    print(words[i], end = " ")
    
    
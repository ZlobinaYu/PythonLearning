# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 20:48:30 2025

@author: yuliya.zlobina
"""

fth = ['вещь 1', 'вещь 2', 'вещь 3']

# Записываем как текст
with open('favorite_things.txt', 'w', encoding='utf-8') as f:
    for item in fth:
        f.write(item + '\n')  # Каждый элемент на новой строке

# Читаем как текст  
with open('favorite_things.txt', 'r', encoding='utf-8') as f:
    lines = f.read().splitlines()  # Читаем и разбиваем на строки

print("Прочитано из текстового файла:")
print(lines)
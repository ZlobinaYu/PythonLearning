# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 20:49:00 2025

@author: yuliya.zlobina
"""

fth = ['вещь 1', 'вещь 2', 'вещь 3']

# Записываем в одну строку через запятую
with open('favorite_things.txt', 'w', encoding='utf-8') as f:
    f.write(','.join(fth))  # "вещь 1,вещь 2,вещь 3"

# Читаем и разбиваем обратно
with open('favorite_things.txt', 'r', encoding='utf-8') as f:
    content = f.read()
    items = content.split(',')  # Разбиваем по запятой

print("Прочитано из текста с разделителями:")
print(items)




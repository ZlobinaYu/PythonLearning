# -*- coding: utf-8 -*-
"""
Редактор Spyder

Это временный скриптовый файл.
"""

n = int(input())


t1 = " программист"
t2 = " программиста"
t3 = " программистов"

if 11 <= n % 100 <= 14 or n % 10 == 0 or 5 <= n % 10 <= 9:
    print(str(n) + t3)
elif 2 <= n % 10 <= 4:
    print(str(n) + t2)
elif n % 10 == 1:
    print(str(n) + t1)



 
    

    

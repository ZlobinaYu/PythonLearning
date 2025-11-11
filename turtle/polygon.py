# -*- coding: utf-8 -*-
"""
Created on Thu Nov  6 13:03:23 2025

@author: yuliya.zlobina
"""

from TurtleWorld import *

world = TurtleWorld()
bob = Turtle()
print("✅ Черепаха создана:", bob)

# Простой рисунок
bob.fd(100)
bob.lt(90)
bob.fd(100)

wait_for_user()
# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

from swampy.TurtleWorld import *

world = TurtleWorld()
bob = Turtle()
bob.delay = 0.01

# Рисуем спираль
for i in range(36):
    bob.fd(i * 3)
    bob.lt(70)

wait_for_user()



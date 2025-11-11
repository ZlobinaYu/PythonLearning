# -*- coding: utf-8 -*-
"""
Created on Fri Nov  7 11:39:18 2025

@author: yuliya.zlobina
"""
import math
from swampy.TurtleWorld import *
world = TurtleWorld()
bob = Turtle()
bob.delay = 0.01

def square (t,lenth):
    for i in range(4):
        fd(t, lenth)
        lt(t)
        
def polygon (t, lenth, n):
    angle = 360 / n
    for i in range(n):
        fd(t, lenth)
        lt(t, angle)    
        
def circle (t, r):
    circumference = 2 * math.pi * r
    n = max(20, int(r / 2))
    lenth = circumference / n
    polygon(t, lenth, n)
    
def arc(t, r, angle):
    arc_length = 2 * math.pi * r * (angle / 360)
    n = max(20, int(angle / 3))
    segment_length = arc_length / n
    segment_angle = angle / n
    for i in range(n):
       fd(t, segment_length)
       lt(t, segment_angle)


arc(bob, 40, 180)  
        
wait_for_user()
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 11:57:03 2025

@author: yuliya.zlobina
"""

import tkinter as tk
import turtle
import random

COLORS = ["red", "blue", "green", "orange", "purple", "gold", "pink", "cyan", "lime"]

class SmartTurtle:
    def __init__(self, canvas):
        self.turtle = turtle.RawTurtle(canvas)
        self.turtle.shape("turtle")
        self.turtle.speed(6)
    
    def draw_star(self, size):
        for _ in range(5):
            self.turtle.forward(size)
            self.turtle.right(144)
    
    def draw_filled_star(self, size, fill_color):
        self.turtle.color("black", fill_color)
        self.turtle.begin_fill()
        self.draw_star(size)
        self.turtle.end_fill()
    
    def clear(self):
        self.turtle.clear()
    
    def penup(self):
        self.turtle.penup()
    
    def pendown(self):
        self.turtle.pendown()
    
    def goto(self, x, y):
        self.turtle.goto(x, y)

# Tkinter окно
root = tk.Tk()
root.title("Мигающая звезда")
root.geometry("400x500")

canvas = tk.Canvas(root, width=400, height=400)
canvas.pack()

screen = turtle.TurtleScreen(canvas)
screen.bgcolor("white")

my_turtle = SmartTurtle(canvas)

def on_star_button_click():
    my_turtle.clear()
    my_turtle.penup()
    my_turtle.goto(-50, 30)
    my_turtle.pendown()
    color = random.choice(COLORS)
    my_turtle.draw_filled_star(100, color)

button = tk.Button(root, text="Новая звезда", command=on_star_button_click)
button.pack(pady=10)

root.mainloop()
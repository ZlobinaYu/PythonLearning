# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 20:30:13 2025

@author: yuliya.zlobina
"""
import pickle

fth = ['вещь 1', 'вещь 2', 'вещь 3']
with open('favorite_things.dat', 'wb') as f1:
    pickle.dump(fth, f1)
    
with open('favorite_things.dat', 'rb') as f2:
    loaded_game_data = pickle.load(f2)
    
print(loaded_game_data)
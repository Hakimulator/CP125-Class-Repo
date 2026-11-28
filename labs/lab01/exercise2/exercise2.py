# Lab 01 Exercise 2: Camping Logistics
import math

def calculate_tent_cost (participants,tent_capacity,tent_price):
    total_tent = math.ceil(participants/tent_capacity)
    cost = total_tent*tent_price
    return cost

    
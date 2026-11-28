# Lab 01 Exercise 1: Road Trip Budgeter

def is_budget_sufficient (one_way_km,budget):
    cost = one_way_km*0.2*2
    sufficient = bool(budget>=cost)
    return sufficient

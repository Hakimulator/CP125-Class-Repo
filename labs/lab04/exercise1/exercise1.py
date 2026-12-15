# Lab 04 Exercise 1: Above the Class Average
def count_above_average (mark_list):
    total=0
    average=0
    above_average=0
    if len(mark_list)==0:
        return 0
    average = sum(mark_list)/len(mark_list)
    for item in mark_list:
        if item > average:
            above_average+=1
    return above_average
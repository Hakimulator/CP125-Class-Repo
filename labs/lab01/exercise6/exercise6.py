# Lab 01 Exercise 6: Leap Year Detector
def is_leap_year(year):
     leap=bool(year%4== 0)
     leap=bool(year%400==0)
     return leap
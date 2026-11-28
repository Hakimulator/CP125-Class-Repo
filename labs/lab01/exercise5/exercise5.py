# Lab 01 Exercise 5: Triangle Checker
def is_valid_triangle(a, b, c):
    side1=bool(a+b >c)
    side2=bool(a+c>b)
    side3=bool(b+c>a)
    valid=bool(side1 and side2 and side3)
    return valid
# Lab 03 Exercise 1: Pixel Brightness Checker

def count_bright_spots(pixels):
    bright_spots = 0
    for  i in range (1,len(pixels)-1):
        if (pixels[i-1] < pixels[i]) and (pixels[i+1] < pixels[i]):
            bright_spots += 1
    return bright_spots


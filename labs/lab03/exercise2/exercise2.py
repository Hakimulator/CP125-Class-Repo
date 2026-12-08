# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations,name):
    for i in range (len(stations)):
        if name==stations[i]:
            return i
    return -1
        
def count_stops(stations,start,end,):
    if find_station(stations,start) == -1 or find_station(stations,end)==-1:
        return -1
    start_station = find_station(stations,start)
    stop_station= find_station(stations,end)
    return (stop_station-start_station)


# -*- coding: utf-8 -*-
"""
Created on Tue Jun 16 20:19:51 2026

@author: bacon
"""

import random

#trainArrival = input("Did train arrive?: ") # Yes/No, yes/no, or y/n
#arrivalTime = input("Train ETA: ") # how long will it take to get there

def trainProcedure(trainArrival, arrivalTime): # synchronized scheduling
    if trainArrival == "yes" or trainArrival == "Yes" or trainArrival == "y": # train arrived
        print("Picking up commuter!")
        routeProcedure()
        
    elif arrivalTime <= 10: # wait till train arrives
        for i in range(arrivalTime):
            print("Waiting for commuter...")
        
        trainProcedure("y", 0) # pick up commuter by setting arrival to yes
    
    elif (trainArrival == "no" or trainArrival == "No" or trainArrival == "n") and arrivalTime > 10: # no train, not close
        print("Block Missed! Moving to next station.")
        routeProcedure()

    else: # incorrect format
        print("Incorrect Formatting. Please use Yes and No, or y and n, then try again.")
        


def routeProcedure():
    stops = [] # how many stops are there
    distance = [] # set distance for stops
    
    stopNum = random.randint(0, 10) # how many stops

    for i in range(stopNum): # queue stops
        stops.append(i)
        distance.append(random.randint(0, 5)) # decide distance for each stopNum

    total_distance = sum(distance) # full route time

    if total_distance <= 10: # no time conflict
        for i in stops:
            print("Full Route Approved! Next stop: ", i)

    else:
        print("Route exceeds allocated time. Updated Stops as follows:")
        
        newStops = [] # updated stop list
        running_total = 0 # keep track of approved route time
        
        # zip pairs two items in a list, ex [1] & [a] = (1,a)
        for stop, dist in zip(stops, distance): # check each stop with its distance
            if running_total + dist <= 10: # stop fits within allocated time
                newStops.append(stop)
                running_total += dist # update approved route time

        for i in newStops:
            print("New Route Approved! Next stop: ", i)
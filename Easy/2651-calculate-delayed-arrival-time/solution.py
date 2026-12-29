class Solution(object):
    def findDelayedArrivalTime(self, arrivalTime, delayedTime):
        New_arrival_time = (arrivalTime + delayedTime) % 24
        return New_arrival_time

       
        

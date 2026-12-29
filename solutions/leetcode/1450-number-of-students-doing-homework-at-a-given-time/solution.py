class Solution:
    def busyStudent(self, startTime, endTime, queryTime):
        return sum(a <= queryTime <= b for a,b in zip(startTime, endTime))

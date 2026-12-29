class Solution:
    def earliestTime(self, tasks):
        return min(start+duration for start,duration in tasks)

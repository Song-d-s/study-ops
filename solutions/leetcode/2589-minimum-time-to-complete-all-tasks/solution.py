class Solution:
    def findMinimumTime(self, tasks):
        used = [0]*2001
        for a,b,d in sorted(tasks,key=lambda t:t[1]):
            left = d-sum(used[a:b+1])
            while left>0:
                if not used[b]:
                    used[b] = 1
                    left -= 1
                b -= 1
        return sum(used)

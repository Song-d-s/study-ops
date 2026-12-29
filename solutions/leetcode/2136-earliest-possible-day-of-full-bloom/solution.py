class Solution:
    def earliestFullBloom(self, plantTime, growTime):
        t = ans = 0
        for g,p in sorted(zip(growTime,plantTime),reverse=True):
            t += p
            ans = max(ans,t+g)
        return ans

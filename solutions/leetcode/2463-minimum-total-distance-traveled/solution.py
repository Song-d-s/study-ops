class Solution:
    def minimumTotalDistance(self, robot, factory):
        robot.sort()
        n = len(robot)
        dp = [0]+[float('inf')]*n
        for x,cap in sorted(factory):
            for i in range(n,0,-1):
                cost = 0
                for j in range(i-1,max(-1,i-cap-1),-1):
                    cost += abs(robot[j]-x)
                    dp[i] = min(dp[i],dp[j]+cost)
        return dp[n]

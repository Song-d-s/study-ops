class Solution:
    def calculateScore(self, s):
        stacks = [[] for _ in range(26)]
        ans = 0
        for i,c in enumerate(s):
            x = ord(c)-97
            if stacks[25-x]:
                ans += i-stacks[25-x].pop()
            else:
                stacks[x].append(i)
        return ans

class Solution:
    def findTheLongestBalancedSubstring(self, s):
        zeros = ones = best = 0
        for c in s:
            if c == '0':
                zeros = 1 if ones else zeros+1
                ones = 0
            else:
                ones += 1
                best = max(best,2*min(zeros,ones))
        return best

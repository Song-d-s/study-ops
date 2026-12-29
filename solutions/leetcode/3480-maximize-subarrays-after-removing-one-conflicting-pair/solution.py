class Solution:
    def maxSubarrays(self, n, conflictingPairs):
        end = [[] for _ in range(n+1)]
        for a,b in conflictingPairs:
            end[max(a,b)].append(min(a,b))
        first = second = ans = 0
        gain = [0]*(n+1)
        for i in range(1,n+1):
            for x in end[i]:
                if x>=first:
                    first,second = x,first
                elif x>second:
                    second = x
            ans += i-first
            gain[first] += first-second
        return ans+max(gain)

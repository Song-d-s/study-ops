class Solution:
    def countSubarray(self, arr, m):
        def count(k):
            v = len(arr)
            freq = [0]*(2*v+1)
            freq[v] = 1
            less = ans = 0
            for x in arr:
                if x >= k:
                    less += freq[v]
                    v += 1
                else:
                    v -= 1
                    less -= freq[v]
                ans += less
                freq[v] += 1
            return ans
        return (count(m)-count(m+1)) % 1000000007

class Solution:
    def beautifulSplits(self, nums):
        s = bytes(nums)
        n = len(s)
        ans = 0
        for i in range(1,n-1):
            same = s.startswith(s[:i],i)
            if same:
                ans += n-2*i
            end = min((n-i)//2,i-1 if same else n)
            for size in range(1,end+1):
                if s.startswith(s[i:i+size],i+size):
                    ans += 1
        return ans

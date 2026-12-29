class Solution:
    def longestSubstring(self, s):
        seen={0:-1}
        bits=[1<<i for i in range(26)]
        mask=ans=0
        for i,c in enumerate(s):
            mask ^= bits[ord(c)-97]
            start=seen.setdefault(mask,i)
            for b in bits:
                j=seen.get(mask^b,i)
                if j<start: start=j
            ans=max(ans,i-start)
        return ans

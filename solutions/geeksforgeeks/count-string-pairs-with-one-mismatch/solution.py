class Solution:
    def countPairs(self, arr):
        prefix={}
        suffix={}
        seen={}
        full={}
        ans=0
        for word in arr:
            right=[0]*(len(word)+1)
            for i in range(len(word)-1,-1,-1):
                right[i]=suffix.setdefault((word[i],right[i+1]),len(suffix)+1)
            left=0
            ans-=len(word)*full.get(word,0)
            full[word]=full.get(word,0)+1
            for i,c in enumerate(word):
                key=(left,right[i+1])
                freq=seen.get(key,0)
                ans+=freq
                seen[key]=freq+1
                left=prefix.setdefault((left,c),len(prefix)+1)
        return ans

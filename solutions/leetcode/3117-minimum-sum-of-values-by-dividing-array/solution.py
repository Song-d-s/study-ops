class Solution:
    def minimumValueSum(self, nums, andValues):
        dp = {(0,-1):0}
        m = len(andValues)
        inf = float('inf')
        for x in nums:
            nxt = {}
            for (j,v),cost in dp.items():
                if j==m:
                    continue
                a = v&x
                if a&andValues[j]!=andValues[j]:
                    continue
                nxt[j,a] = min(nxt.get((j,a),inf),cost)
                if a==andValues[j]:
                    nxt[j+1,-1] = min(nxt.get((j+1,-1),inf),cost+x)
            dp = nxt
        return dp.get((m,-1),-1)

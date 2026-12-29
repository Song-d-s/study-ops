class Solution:
    def canPartition(self, arr, k, m):
        from collections import deque
        lo,hi=deque(),deque()
        left=0
        last=[0]
        for i,x in enumerate(arr):
            while lo and arr[lo[-1]]>=x: lo.pop()
            while hi and arr[hi[-1]]<=x: hi.pop()
            lo.append(i)
            hi.append(i)
            while arr[hi[0]]-arr[lo[0]]>m:
                if lo[0]==left: lo.popleft()
                if hi[0]==left: hi.popleft()
                left+=1
            ok=i+1>=k and last[i+1-k]>=left
            last.append(i+1 if ok else last[-1])
        return last[-1]==len(arr)

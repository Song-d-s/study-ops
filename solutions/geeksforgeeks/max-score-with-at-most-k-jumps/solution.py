class Solution:
    def getScore(self, arr, k):
        from collections import deque
        q = deque()
        for i,x in enumerate(arr):
            while q and q[0][0]<i-k:
                q.popleft()
            score = x + (q[0][1] if q else 0)
            while q and q[-1][1]<=score:
                q.pop()
            q.append((i,score))
        return score

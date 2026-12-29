class Solution:
    def maximumValueSum(self, board):
        from heapq import nlargest
        from itertools import combinations
        a = []
        for i,row in enumerate(board):
            a.extend(nlargest(3,((v,i,j) for j,v in enumerate(row))))
        counts = {}
        candidates = []
        for v,i,j in sorted(a,reverse=True):
            if counts.get(j,0)<3:
                candidates.append((v,i,j))
                counts[j] = counts.get(j,0)+1
                if len(candidates)==11:
                    break
        best = -10**20
        for x,y,z in combinations(candidates,3):
            if len({x[1],y[1],z[1]})==3 and len({x[2],y[2],z[2]})==3:
                best = max(best,x[0]+y[0]+z[0])
        return best

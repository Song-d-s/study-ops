class Solution:
    def maxScore(self,cardPoints,k):
        best=s=sum(cardPoints[:k])
        for i in range(1,k+1):
            s+=cardPoints[-i]-cardPoints[k-i]
            best=max(s,best)
        return best

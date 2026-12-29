class Solution:
    def countBalanced(self, arr):
        counts={0:1}
        balance=ans=0
        for word in arr:
            for c in word: balance+=1 if c in 'aeiou' else -1
            n=counts.get(balance,0)
            ans+=n
            counts[balance]=n+1
        return ans

class Solution:
    def primeFrequency(self, arr, k):
        from collections import Counter
        freq = Counter(arr)
        n = max(freq.values())
        prime = [False,False]+[True]*(n-1)
        for i in range(2,int(n**0.5)+1):
            if prime[i]:
                for j in range(i*i,n+1,i):
                    prime[j] = False
        return sorted(x for x,c in freq.items() if c>=k and prime[c])

class Solution:
    def minimumTimeToInitialState(self, word, k):
        n = len(word)
        z = [0]*n
        l = r = 0
        for i in range(1,n):
            if i<r:
                z[i] = min(r-i,z[i-l])
            while i+z[i]<n and word[z[i]]==word[i+z[i]]:
                z[i] += 1
            if i+z[i]>r:
                l,r = i,i+z[i]
            if i%k==0 and r==n and i+z[i]==n:
                return i//k
        return (n+k-1)//k

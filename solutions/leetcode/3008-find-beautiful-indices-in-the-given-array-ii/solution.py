class Solution:
    def beautifulIndices(self, s, a, b, k):
        def indices(p):
            t = p+'#'+s
            pi = [0]*len(t)
            j = 0
            ans = []
            for i in range(1,len(t)):
                while j and t[i]!=t[j]:
                    j = pi[j-1]
                j += t[i]==t[j]
                pi[i] = j
                if j==len(p):
                    ans.append(i-2*j)
            return ans
        right = indices(b)
        j = 0
        result = []
        for i in indices(a):
            while j<len(right) and right[j]<i-k:
                j += 1
            if j<len(right) and right[j]<=i+k:
                result.append(i)
        return result

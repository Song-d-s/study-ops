class Solution:
    def longestSubsequence(self, arr):
        length = [-1]*32
        length[0] = 0
        paths = [None]*32
        for x in arr:
            k = x.bit_count()
            old = length[:]
            prev = paths[:]
            for j in range(k+1):
                z = j^k
                if old[j]>=0 and old[j]+1>length[z]:
                    length[z] = old[j]+1
                    paths[z] = (x,prev[j])
        node = paths[length.index(max(length))]
        ans = []
        while node:
            x,node = node
            ans.append(x)
        return ans[::-1]

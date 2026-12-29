class Solution:
    def exactlyK(self, arr, k):
        def atmost(limit):
            freq = {}
            left = total = 0
            for i,x in enumerate(arr):
                freq[x] = freq.get(x,0)+1
                while len(freq)>limit:
                    y = arr[left]
                    freq[y] -= 1
                    if not freq[y]:
                        del freq[y]
                    left += 1
                total += i-left+1
            return total
        return atmost(k)-atmost(k-1)

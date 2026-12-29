class Solution:
    def duplicateZeros(self, arr):
        out = []
        for x in arr:
            out.append(x)
            if x == 0:
                out.append(0)
        arr[:] = out[:len(arr)]

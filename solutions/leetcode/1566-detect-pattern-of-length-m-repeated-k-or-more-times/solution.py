class Solution:
    def containsPattern(self, arr, m, k):
        run = 0
        for i in range(m, len(arr)):
            run = run+1 if arr[i] == arr[i-m] else 0
            if run == (k-1)*m:
                return True
        return False

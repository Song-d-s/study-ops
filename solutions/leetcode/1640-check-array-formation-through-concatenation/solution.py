class Solution:
    def canFormArray(self, arr, pieces):
        by_start = {p[0]: p for p in pieces}
        i = 0
        while i < len(arr):
            p = by_start.get(arr[i])
            if not p or arr[i:i+len(p)] != p:
                return False
            i += len(p)
        return True

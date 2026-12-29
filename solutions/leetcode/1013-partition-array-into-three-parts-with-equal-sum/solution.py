class Solution:
    def canThreePartsEqualSum(self, arr):
        target, rem = divmod(sum(arr), 3)
        if rem:
            return False
        parts = current = 0
        for x in arr[:-1]:
            current += x
            if current == target:
                current = 0
                parts += 1
                if parts == 2:
                    return True
        return False

class Solution:
    def countDistinct(self, nums, k, p):
        root = {}
        total = 0
        for i in range(len(nums)):
            node = root
            count = 0
            for x in nums[i:]:
                count += x%p==0
                if count>k:
                    break
                if x not in node:
                    node[x] = {}
                    total += 1
                node = node[x]
        return total

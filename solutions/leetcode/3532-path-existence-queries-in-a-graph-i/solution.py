class Solution:
    def pathExistenceQueries(self, n, nums, maxDiff, queries):
        group = [0]
        for a,b in zip(nums,nums[1:]):
            group.append(group[-1]+(b-a>maxDiff))
        return [group[a]==group[b] for a,b in queries]

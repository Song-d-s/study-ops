class Solution:
    def minSplitMerge(self, nums1, nums2):
        from collections import deque
        target = tuple(nums2)
        start = tuple(nums1)
        queue = deque([(start,0)])
        seen = {start}
        n = len(start)
        while queue:
            row,d = queue.popleft()
            if row==target:
                return d
            for i in range(n):
                for j in range(i+1,n+1):
                    rest = row[:i]+row[j:]
                    for p in range(len(rest)+1):
                        new = rest[:p]+row[i:j]+rest[p:]
                        if new not in seen:
                            seen.add(new)
                            queue.append((new,d+1))

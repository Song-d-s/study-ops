class Solution:
    def handleQuery(self, nums1, nums2, queries):
        bits = int(''.join(map(str,reversed(nums1))),2)
        total = sum(nums2)
        ans = []
        for op,l,r in queries:
            if op==1:
                bits ^= ((1<<(r-l+1))-1)<<l
            elif op==2:
                total += l*bits.bit_count()
            else:
                ans.append(total)
        return ans

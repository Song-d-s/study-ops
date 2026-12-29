class Solution:
    def countPairs(self, nums):
        from collections import Counter
        freq = Counter()
        ans = 0
        for x in sorted(nums):
            digits = list(str(x))
            n = len(digits)
            possible = {x}
            for i in range(n):
                for j in range(i+1,n):
                    digits[i],digits[j] = digits[j],digits[i]
                    possible.add(int(''.join(digits)))
                    for u in range(i+1,n):
                        for v in range(u+1,n):
                            digits[u],digits[v] = digits[v],digits[u]
                            possible.add(int(''.join(digits)))
                            digits[u],digits[v] = digits[v],digits[u]
                    digits[i],digits[j] = digits[j],digits[i]
            ans += sum(freq[y] for y in possible)
            freq[x] += 1
        return ans

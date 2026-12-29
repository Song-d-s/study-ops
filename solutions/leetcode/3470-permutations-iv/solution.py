class Solution:
    def permute(self, n, k):
        from math import factorial
        left = list(range(1,n+1))
        ans = []
        for m in range(n,0,-1):
            ways = factorial(m//2)*factorial((m-1)//2)
            for x in left:
                if ans and x%2==ans[-1]%2 or not ans and n%2 and x%2==0:
                    continue
                if k>ways:
                    k -= ways
                else:
                    ans.append(x)
                    left.remove(x)
                    break
            else:
                return []
        return ans

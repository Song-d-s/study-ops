class Solution:
    def maxAmount(self, arr, k):
        arr.sort(reverse=True)
        arr.append(0)
        ans = 0
        for i in range(1,len(arr)):
            h = arr[i-1]
            qty = min(k,i*(h-arr[i]))
            levels,extra = divmod(qty,i)
            ans += i*levels*(2*h-levels+1)//2 + extra*(h-levels)
            k -= qty
            if not k:
                break
        return ans%1000000007

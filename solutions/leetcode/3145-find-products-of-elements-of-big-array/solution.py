class Solution:
    def findProductsOfElements(self, queries):
        def prefix(k):
            n = cnt = bits = score = 0
            for i in range(k.bit_length(),-1,-1):
                half = (1<<i)//2
                block = (cnt<<i)+i*half
                if block<=k:
                    k -= block
                    n |= 1<<i
                    score += (bits<<i)+i*(i-1)//2*half
                    cnt += 1
                    bits += i
            while k:
                score += (n&-n).bit_length()-1
                n &= n-1
                k -= 1
            return score
        return [pow(2,prefix(b+1)-prefix(a),m) for a,b,m in queries]

class Solution:
    def convertToWords(self, n):
        small = 'Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen'.split()
        tens = '_ _ Twenty Thirty Forty Fifty Sixty Seventy Eighty Ninety'.split()
        def words(x):
            if x<20: return small[x]
            if x<100: return tens[x//10]+(' '+small[x%10] if x%10 else '')
            for v,s in [(10**9,'Billion'),(10**6,'Million'),(1000,'Thousand'),(100,'Hundred')]:
                if x>=v: return words(x//v)+' '+s+(' '+words(x%v) if x%v else '')
        return words(n)

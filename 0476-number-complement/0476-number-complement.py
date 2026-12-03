class Solution:
    def findComplement(self, num: int) -> int:
        if num == 1: return 0

        counter = num
        bit = 1
        while (counter-bit) > 0:
            counter -= bit
            bit *= 2
        
        res = 0
        while bit > 0:
            if bit <= num:
                num -= bit
            else:
                res += bit
            bit //= 2

        return res
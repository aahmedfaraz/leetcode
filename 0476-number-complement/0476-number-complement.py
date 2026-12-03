class Solution:
    def findComplement(self, num: int) -> int:
        if num == 1: return 0

        bitval = 1
        xorval = 0
        while xorval < num:
            xorval += bitval
            bitval *= 2
        
        if xorval == 0:
            return 0
        
        return num ^ xorval
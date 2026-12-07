class Solution:
    def bitwiseComplement(self, n: int) -> int:
        if n == 0: return 1
        reps = 0
        while reps < n:
            reps = (reps*2) + 1
        return n ^ reps
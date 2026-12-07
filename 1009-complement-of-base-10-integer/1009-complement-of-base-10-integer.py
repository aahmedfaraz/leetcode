class Solution:
    def bitwiseComplement(self, n: int) -> int:
        return n ^ int(f'0b{'1'*len(bin(n)[2:])}', 2)
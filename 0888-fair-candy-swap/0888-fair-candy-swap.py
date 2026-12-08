
class Solution:
    def fairCandySwap(self, aliceSizes: List[int], bobSizes: List[int]) -> List[int]:
        sum_a = sum(aliceSizes)
        sum_b = sum(bobSizes)

        diff = (sum_a - sum_b) // 2

        bob_set = set(bobSizes)

        for a in aliceSizes:
            b = a - diff

            if b in bob_set:
                return [a, b]

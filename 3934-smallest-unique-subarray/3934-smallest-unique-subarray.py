
from collections import Counter

class Solution:
    def smallestUniqueSubarray(self, nums: list[int]) -> int:
        n = len(nums)

        # names[k][i] represents the ID of a subarray
        # starting at i with length 2^k.
        names = [nums]

        # Build IDs for subarrays of lengths 2, 4, 8, 16...
        for k in range(n.bit_length() - 1):
            half = 1 << k
            ids = {}

            names.append([
                ids.setdefault(pair, len(ids))
                for pair in zip(names[k], names[k][half:])
            ])

        # Check whether any subarray of this length is unique.
        def found(length: int) -> bool:
            k = length.bit_length() - 1
            half = 1 << k

            # Two overlapping blocks cover the entire subarray.
            counts = Counter(
                zip(names[k], names[k][length - half:])
            )

            return 1 in counts.values()

        # Binary search for the minimum valid length.
        left, right = 1, n
        ans = n

        while left <= right:
            mid = (left + right) // 2

            if found(mid):
                ans = mid
                right = mid - 1
            else:
                left = mid + 1

        return ans

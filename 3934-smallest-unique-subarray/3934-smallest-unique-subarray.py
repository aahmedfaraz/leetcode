# two primes numbers for double hashing
PRIME1 = 1_000_000_007
PRIME2 = 1_000_000_009
base = 10

class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        # Handle the base case
        n = len(nums)
        if n == 1: return 1

        # Check if a single unique number exist
        freqs = {}
        uniques = 0
        for num in nums:
            freq = freqs.get(num)
            if freq is not None:
                if freq > 1:
                    continue
                if freqs[num] == 1: # if prevous unique is not unique anymore
                    uniques -= 1
                freqs[num] += 1
            else:
                freqs[num] = 1
                uniques += 1
        if uniques > 0:
            return 1
        
        # Using binary search, check if any unique sub array exist of length two or more
        left = 2
        right = n-1
        while left <= right:
            length = (right + left) >> 1
            freqs = {}
            uniques = 0

            # Create hashes of initial imaginary subarray
            hash1 = 0
            hash2 = 0
            for i in range(length):
                num = nums[i]
                hash1 *= base
                hash1 += num
                hash1 %= PRIME1
                hash2 *= base
                hash2 += num
                hash2 %= PRIME2

            freqs[(hash1, hash2)] = 1
            uniques += 1

            # calculate power value
            powerval1 = base
            powerval2 = base
            for _ in range(length-2):
                powerval1 *= base
                powerval1 %= PRIME1
                powerval2 *= base
                powerval2 %= PRIME2

            # Now create all subarrays of current length
            for nextindex in range(length, n):
                # get the value to remove
                prevval = nums[nextindex-length]

                # create hashes of the subarr and update freqs and uniques
                # values to subract
                oldpart1 = (prevval * powerval1) % PRIME1
                oldpart2 = (prevval * powerval2) % PRIME2
                # valeus to add
                newpart1 = nums[nextindex]
                newpart2 = nums[nextindex]
                # subtract old part
                hash1 -= oldpart1
                hash2 -= oldpart2
                # shift remaining elements power
                hash1 *= base
                hash2 *= base
                # add new part
                hash1 += newpart1
                hash2 += newpart2
                # final modulus
                hash1 %= PRIME1
                hash2 %= PRIME2

                finalhash = (hash1, hash2)

                freq = freqs.get(finalhash)
                if freq is not None:
                    if freq > 1:
                        continue
                    if freq == 1:
                        uniques -= 1
                    freqs[finalhash] += 1
                else:
                    freqs[finalhash] = 1
                    uniques += 1

            if uniques > 0:
                right = length-1
            else:
                if length == n-1:
                    return n
                left = length+1            

        return left
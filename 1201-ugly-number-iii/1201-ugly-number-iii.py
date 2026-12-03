from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # remove duplicate divisors - O(1) time
        sorter = sorted(set([a, b, c]))

        # remove numbers whose divisors are already available - O(1) time
        nums = []
        for i in range(len(sorter)-1, 0, -1):
            num1 = sorter[i]
            foundDivisor = False
            for j in range(i-1, -1, -1):
                num2 = sorter[j]
                if num1 % num2 == 0:
                    foundDivisor = True
                    break
            if not foundDivisor:
                nums.append(num1)
        nums.append(sorter[0])
        k = len(nums)

        # if only one divisor remains
        if k == 1: 
            return nums[0] * n
        
        # what max value can the answer have - O(1) time
        boundry = min(num * n for num in nums)
        
        # calculate pairwise and collective LCMs in advance - O(1) time
        indv_lcms = []
        collective_lcm = 0

        if k == 2:
            indv_lcms.append(lcm(nums[0], nums[1]))
        else: # k == 3
            for i in range(k):
                num1 = nums[i]
                num2 = nums[0] if i == 2 else nums[i+1]
                indv_lcms.append(lcm(num1, num2))

            collective_lcm = lcm(*nums)

        # set the binary search range
        left = 1
        right = boundry
        total_muls = 0

        # Binary search for the nth ugly number - O(log(boundry)) time
        while left <= right:
            mid = (left + right) >> 1

            # count all multiples upto mid - O(1) time
            total_muls = sum((mid // num) for num in nums)

            # subtract common multiples using pairwise LCMs - O(1) time
            total_muls -= sum((mid // indv_lcm) for indv_lcm in indv_lcms)

            # add back common multiples shared by all three divisors
            if k == 3:
                collective_muls = mid // collective_lcm
                total_muls += (2 * collective_muls)

            # adjust the search range based on the number of multiples found
            if total_muls >= n:
                right = mid - 1
            else:
                left = mid + 1

        return left

# Overall: O(log(boundry)) time and O(1) space
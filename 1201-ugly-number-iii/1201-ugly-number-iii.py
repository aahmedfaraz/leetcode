from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # filter out same divisors among a, b, and c
        sorter = sorted(set([a, b, c]))

        # filter out those numbers whose divisors are already available, to avoid repeating multiples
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

        if k == 1: # if all divisibles are same
            return nums[0] * n
        
        # what max value can the answer have
        boundry = min(num * n for num in nums)
        
        # calculate joint-lcms and collective_lcm in advance
        indv_lcms = []
        collective_lcm = 0

        if k == 2:
            # only indv lcms
            indv_lcms.append(lcm(nums[0], nums[1]))
        else: # k == 3
            # indv lcms
            for i in range(k):
                num1 = nums[i]
                num2 = nums[0] if i == 2 else nums[i+1]
                indv_lcms.append(lcm(num1, num2))
            # coll lcms
            collective_lcm = lcm(*nums)

        # ranges
        left = 1
        right = boundry
        total_muls = 0

        # Binary search the correct boundry
        while left <= right:
            mid = (left + right) >> 1

            # calculate total multiples
            total_muls = sum((mid // num) for num in nums)

            # collect repeated multiples and subtract from total multiples
            total_muls -= sum((mid // indv_lcm) for indv_lcm in indv_lcms)

            # add collective mul if k > 2, because only 2 elements are already addressed
            if k > 2:
                collective_muls = mid // collective_lcm
                total_muls += (2 * collective_muls)

            # shift to other half, if more multiples than n goto left part, else goto right part
            if total_muls >= n:
                right = mid - 1
            else:
                left = mid + 1

        return left
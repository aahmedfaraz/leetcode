class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]

        left = 0
        right = n-1

        while left < right:
            mid = (left + right) >> 1

            if nums[left] < nums[right]:
                return nums[left]
            
            if nums[left] > nums[mid]:
                right = mid
            else:
                left = mid+1
        
        return nums[left]
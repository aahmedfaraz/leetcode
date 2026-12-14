class Solution:
    def wiggleMaxLength(self, nums: list[int]) -> int:
        up = 1
        down = 1

        for i in range(1, len(nums)):
            if nums[i-1] < nums[i]:
                up = down + 1
            elif nums[i-1] > nums[i]:
                down = up + 1
        
        return max(up, down)
class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        maxfreq = 0
        freqs = {}
        ranges = {}

        for i in range(len(nums)):
            num = nums[i]
            if num in freqs:
                freqs[num] += 1
                ranges[num]['right'] = i
            else:
                freqs[num] = 1
                ranges[num] = {'left': i, 'right': i}
            maxfreq = max(maxfreq, freqs[num])
        
        minsize = float('inf')
        for key in freqs:
            if freqs[key] == maxfreq:
                minsize = min(minsize, ranges[key]['right'] - ranges[key]['left'] + 1)
        
        return minsize
class Solution:
    def countLargestGroup(self, n: int) -> int:
        groups = {}
        maxval = 0

        for num in range(1, n+1):
            sumval = 0
            while num > 0:
                sumval += (num % 10)
                num //= 10
            if sumval in groups:
                groups[sumval] += 1
            else:
                groups[sumval] = 1
            maxval = max(maxval, groups[sumval])
            
        count = 0
        for val in groups.values():
            if val == maxval:
                count += 1
        
        return count
class Solution:
    def fallingSquares(self, positions: list[list[int]]) -> list[int]:
        n = len(positions)
        maxval = 0
        ans = []
        heights = []
        
        for i in range(n):
            startA, sizeA = positions[i]
            endA = startA + sizeA

            maxHeight = 0

            for j in range(i):
                startB, sizeB = positions[j]
                endB = startB + sizeB

                if startA < endB and startB < endA:
                    maxHeight = max(maxHeight, heights[j])

            heightA = sizeA + maxHeight

            heights.append(heightA)

            maxval = max(maxval, heightA)

            ans.append(maxval)

        return ans
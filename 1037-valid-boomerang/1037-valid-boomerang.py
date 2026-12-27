class Solution:
    def isBoomerang(self, points: list[list[int]]) -> bool:
        a, b = points[0]
        c, d = points[1]
        e, f = points[2]

        # check uniqueness
        if (a == c and b == d) or (a == e and b == f) or (c == e and d == f):
            return False
        
        # check difference to get slope
        slope01 = float('inf') if c == a else (d - b) / (c - a)
        slope12 = float('inf') if e == c else (f - d) / (e - c)
        slope02 = float('inf') if e == a else (f - b) / (e - a)
        return not (slope01 == slope12 and slope12 == slope02)
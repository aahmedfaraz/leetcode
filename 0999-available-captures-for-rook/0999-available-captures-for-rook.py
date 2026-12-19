
class Solution:
    def numRookCaptures(self, board: List[List[str]]) -> int:

        # Find the rook
        for r in range(8):
            for c in range(8):
                if board[r][c] == 'R':
                    rook_r, rook_c = r, c

        # Four possible directions
        directions = [
            (-1, 0),  # Up
            (1, 0),   # Down
            (0, -1),  # Left
            (0, 1)    # Right
        ]

        count = 0

        for dr, dc in directions:

            r = rook_r + dr
            c = rook_c + dc

            while 0 <= r < 8 and 0 <= c < 8:

                if board[r][c] == 'B':
                    break

                if board[r][c] == 'p':
                    count += 1
                    break

                r += dr
                c += dc

        return count

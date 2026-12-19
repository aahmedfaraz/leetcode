class Solution:
    def numRookCaptures(self, board: list[list[str]]) -> int:
        # Find Rook
        row, col = -1, -1
        for r in range(8):
            found = False
            for c in range(8):
                if board[r][c] == 'R':
                    row, col = r, c
                    found = True
                    break
            if found:
                break

        attacks = 0

        # Travel left
        for c in range(col-1, -1, -1):
            element = board[row][c]
            if element == 'B':
                break
            if element == 'p':
                attacks += 1
                break

        # Travel right
        for c in range(col+1, 8):
            element = board[row][c]
            if element == 'B':
                break
            if element == 'p':
                attacks += 1
                break

        # Travel up
        for r in range(row-1, -1, -1):
            element = board[r][col]
            if element == 'B':
                break
            if element == 'p':
                attacks += 1
                break

        # Travel down
        for r in range(row+1, 8):
            element = board[r][col]
            if element == 'B':
                break
            if element == 'p':
                attacks += 1
                break

        return attacks
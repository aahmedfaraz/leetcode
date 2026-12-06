# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        if not root:
            return 0

        sumval = 0
        que = [root]

        while que:
            node = que.pop()
            if low <= node.val and node.val <= high:
                sumval += node.val
            if node.left:
                que.append(node.left)
            if node.right:
                que.append(node.right)

        return sumval
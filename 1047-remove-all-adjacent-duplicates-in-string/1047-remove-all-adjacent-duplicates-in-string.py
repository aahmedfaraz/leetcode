class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []

        for num in s:
            if stack and stack[-1] == num:
                stack.pop()
            else:
                stack.append(num)
        
        return "".join(stack)
class Solution:
    def minOperations(self, logs: list[str]) -> int:
        stack = []
        for log in logs:
            if log == "./":
                continue
            if log == "../":
                if stack:
                    stack.pop()
                continue
            stack.append(log[:-2])
        return len(stack)
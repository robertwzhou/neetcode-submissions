class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for b in s:
            if b == '(' or b == '{' or b == '[':
                stack.append(b)
            elif stack and stack[-1] == '(' and b == ')':
                stack.pop()
            elif stack and stack[-1] == '{' and b == '}':
                stack.pop()
            elif stack and stack[-1] == '[' and b == ']':
                stack.pop()
            else:
                return False
        return len(stack) == 0
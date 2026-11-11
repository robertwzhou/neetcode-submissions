class Solution:
    def isValid(self, s: str) -> bool:
        def left_bracket(c: str) -> bool:
            return c == "(" or c == "{" or c == "["
        def match(l: str, r: str) -> bool:
            return (l == "(" and r == ")") or (l == "{" and r == "}") or (l == "[" and r == "]")
        
        stack = []
        for c in s:
            if left_bracket(c):
                stack.append(c)
            elif len(stack) > 0 and match(stack[-1], c):
                stack.pop()
            else:
                return False
        return len(stack) == 0
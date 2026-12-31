class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        maxLength = 1
        charIndices = {}
        l = -1
        for r in range(len(s)):
            if s[r] in charIndices:
                l = max(l, charIndices[s[r]])
            charIndices[s[r]] = r
            maxLength = max(maxLength, r - l)
        return maxLength
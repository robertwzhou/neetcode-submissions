class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        char_counts = [0 for _ in range(26)]
        for c in s:
            char_counts[ord(c) - ord('a')] += 1
        for c in t:
            char_counts[ord(c) - ord('a')] -= 1
        for count in char_counts:
            if count != 0:
                return False
        return True
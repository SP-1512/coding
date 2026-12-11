class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        if len(s)== 1:
            return False
        return s in (s + s)[1:-1]
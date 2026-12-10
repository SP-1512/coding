class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        ans = 0
        for i in columnTitle:
            n = ord(i)
            ans = ans*26 + (n - 64)
        return ans
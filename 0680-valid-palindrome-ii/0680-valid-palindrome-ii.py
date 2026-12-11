class Solution:
    def check(self, s):
        i = 0
        j = len(s) - 1
        while i<j:
            if s[i] == s[j]:
                i += 1
                j -= 1
            else:
                return False
        return True 
    def validPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        while i<j:
            if s[i] == s[j]:
                i += 1
                j -= 1
            else:
                return self.check(s[i+1:j+1]) or self.check(s[i:j])
        return True


class Solution:
    def reverseWords(self, s: str) -> str:
        ans = ""
        ll = s.split()
        for i in range(0,len(ll)):
            if i != len(ll)-1:
                ans = ans + ll[i][::-1] + " "
            if i == len(ll)-1:
                ans = ans + ll[i][::-1]
        return ans
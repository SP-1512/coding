class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        alpha = 0 
        num = 0
        for i in coordinates:
            if i.isalpha():
                alpha = int(ord(i) - ord("a"))
            else:
                num = int(i)
        if (alpha%2==0 and num%2==0) or (alpha%2!=0 and num%2!=0):
            return True
        else:
            return False
class Solution:
    def countSeniors(self, details: List[str]) -> int:
        c = 0
        for i in details:
            t = i[11] + i[12]
            if int(t)>60:
                c += 1
        return c
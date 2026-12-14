class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        ans = 0
        for i in commands:
            if i == "DOWN":
                ans += n
            elif i == "RIGHT":
                ans += 1
            elif i == "LEFT":
                ans -= 1
            elif i == "UP":
                ans -= n
        if ans < n*n:
            return ans
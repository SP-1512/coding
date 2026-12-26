class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = []
        freq = {}
        for i in bulbs:
            freq[i] = freq.get(i, 0) + 1
        for x,y in freq.items():
            if y%2 != 0:
                ans.append(x)
        ans.sort()
        return ans
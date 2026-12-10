class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}
        for i in range(len(nums)):
            pos[nums[i]] = i
        for i in operations:
            x,y = i
            t = pos[x]
            nums[t] = y
            pos[y] = t
            del pos[x]
        return nums
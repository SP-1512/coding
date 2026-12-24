class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        c = 0
        for i in range(0,len(nums)):
            for j in range(i, len(nums)):
                if nums[i]+nums[j] < target and i<j:
                    c += 1
        return c
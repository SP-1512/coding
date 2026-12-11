class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        dic = {}
        for i in nums:
            dic[i] = dic.get(i, 0) + 1
        
        ll = []
        result = sorted(dic.items(), key = lambda x:(x[1],-x[0]))
        
        for i,j in result:
            for k in range(0,j):
                ll.append(i)
        
        return ll
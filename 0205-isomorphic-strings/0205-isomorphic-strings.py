class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freq = {}
        freq1 = {}
        for x,y in enumerate(s):
            if y not in freq:
                freq[y] = []
            freq[y].append(x)
        for x,y in enumerate(t):
            if y not in freq1:
                freq1[y] = []
            freq1[y].append(x)
        return list(freq.values()) == list(freq1.values())
        
        
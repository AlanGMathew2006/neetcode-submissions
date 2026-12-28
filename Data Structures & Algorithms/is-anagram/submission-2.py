class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        Count_S = {}
        Count_T = {}

        for char in s:
            Count_S[char] = Count_S.get(char, 0) + 1
        
        for char in t:
            Count_T[char] = Count_T.get(char, 0) + 1

        if Count_S == Count_T:
            return True
        return False
            



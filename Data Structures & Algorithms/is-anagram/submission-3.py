class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        a_s=[0]*26
        a_t=[0]*26

        for i in range(len(s)):
            a_s[ord(s[i])-ord('a')]+=1
            a_t[ord(t[i])-ord('a')]+=1

        return a_s==a_t


        
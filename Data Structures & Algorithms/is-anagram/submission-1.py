class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l_s=len(s)
        l_t=len(t)

        if(l_s!=l_t):
            return False
        
        d_s,d_t={},{}
        c_s,c_t=0,0
        for i in range(l_s):
            d_s[s[i]]=1+d_s.get(s[i],0)
            d_t[t[i]]=1+d_t.get(t[i],0)
        
        return d_s==d_t
            
class Solution:

    def Pali(self,s: str)-> int:
        a=s
        b=s[::-1]
        if a==b:
            return len(a)
        else:
            return 0

    def longestPalindrome(self, s: str) -> str:
        n=len(s)
        if n==0:
            return ""

        ans=s[0]
        
        l=0
        for i in range(0,n-1):
            for j in range(i+1,n+1):
                c=s[i:j]
                if self.Pali(c) > l:
                    l=self.Pali(c)
                    ans=c

        return ans

        
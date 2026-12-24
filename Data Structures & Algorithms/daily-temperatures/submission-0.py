class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        l=len(temperatures)
        res=[0]*l

        for i in range(len(temperatures)-1):
            j=i+1
            while(temperatures[j]<=temperatures[i]):
                j=j+1
                if j==l:
                    break
            if j!=l:
                res[i]=j-i
        
        return res

        

        
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        counter=0
        res=[]
        
        for i in range(len(nums)):
            if nums[i]==val:
                counter+=1
            else:
                res.append(nums[i])
        
        for i in range(len(res)):
            nums[i] = res[i]

        ans=len(nums)-counter
        return ans



        
        
        
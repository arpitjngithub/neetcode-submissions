class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s=set(nums)
        s_l=len(s)
        if(s_l==len(nums)):
            return False
        else:
            return True
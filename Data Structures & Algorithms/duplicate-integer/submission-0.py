class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s=set(nums)
        ns=len(s)
        n=len(nums)
        if(n==ns):
            return False
        else:
            return True
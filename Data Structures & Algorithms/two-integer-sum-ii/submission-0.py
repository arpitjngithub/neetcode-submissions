class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        i=0
        j=n-1
        while(i<j):

            if nums[i]+nums[j]==target:
                return [i+1,j+1]
            if nums[i]+nums[j]>target:
                j=j-1
                continue
            if nums[i]+nums[j]<target:
                i=i+1
                continue
        return -1

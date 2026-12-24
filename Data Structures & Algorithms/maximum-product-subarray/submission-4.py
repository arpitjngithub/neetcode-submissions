class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0

        curr_max=curr_min=result=nums[0]

        for x in nums[1:]:

            cand1=x
            cand2=curr_min*x
            cand3=curr_max*x

            new_max=max(cand1,cand2,cand3)
            new_min=min(cand1,cand2,cand3)

            curr_max,curr_min=new_max,new_min

            result=max(result,curr_max)

        return result
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=1+d.get(nums[i],0)
        
        arr=[]
        for a,cnt in d.items():
            arr.append([cnt,a])

        arr.sort()
        res=[]

        while len(res)<k:
            res.append(arr.pop()[1])
        return res

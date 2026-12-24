class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s={}
        n=len(nums)
        for i in range(n):
            s[nums[i]]=1+s.get(nums[i],0)
        arr=[]
        for a,cnt in s.items():
            arr.append([cnt,a])
        arr.sort()

        res=[]
        while len(res)<k:
            res.append(arr.pop()[1])
        return res


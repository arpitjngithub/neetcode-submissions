class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        i=0
        j=n-1
        area=0
        max_area=0
        while(i<j):
            area = (j-i)*min(heights[i],heights[j])
            max_area=max(area,max_area)
            if(heights[j]>heights[i]):
                i=i+1
            else:
                j=j-1
        return max_area
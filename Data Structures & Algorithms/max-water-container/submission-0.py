class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1
        sum1=0
        while l<r:
            sum1=max(sum1,min(heights[l],heights[r])*(r-l))
            if heights[l]>heights[r]:
                r-=1
            else:
                l+=1
        return sum1
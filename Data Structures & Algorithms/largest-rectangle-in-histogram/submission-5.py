
from collections import deque
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        dq=deque()
        area=0
        n=len(heights)
        for i in range(n):
            while dq and heights[dq[-1]]>=heights[i]:
                x=dq.pop()
                if dq:
                    length=(i-1)-dq[-1]
                else:
                    length=x-(-1)
                area=max(area,length*heights[x])
            dq.append(i)
        r=n-1
        while dq:
            x=dq.pop()
            if dq:
                length=r-dq[-1]
            else:
                length=r-(-1)
            area=max(area,length*heights[x])
        return area
            
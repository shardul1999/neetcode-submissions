
from collections import deque
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        dq = deque()
        area=float('-inf')
        for i in range(len(heights)):
            while dq and heights[dq[-1]]>=heights[i]:
                y=dq.pop()
                z=dq[-1] if dq else -1
                area=max(area,heights[y]*(i-z-1))
                
            dq.append(i)
        x=len(heights)
        while dq:
                y=dq.pop()
                z=dq[-1] if dq else -1
                area=max(area,heights[y]*(x-z-1))
        return area
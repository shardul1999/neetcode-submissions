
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
                    l=dq[-1]
                else:
                    l=-1
                area=max(area,(i-l-1)*heights[x])
            dq.append(i)
        r=n-1
        while dq:
            x=dq.pop()
            if dq:
                l=dq[-1]
            else:
                l=-1
            area=max(area,(r-l)*heights[x])
        return area
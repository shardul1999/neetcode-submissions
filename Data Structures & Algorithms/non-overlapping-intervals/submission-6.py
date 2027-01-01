class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        ans=0
        l=sorted(intervals,key=lambda kv:kv[1])
        y=l[0][1]
        for i in range(1,len(l)):
            if l[i][0]<y:
                ans+=1
            else:
                y=l[i][1]
        return ans

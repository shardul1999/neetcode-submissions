class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if len(intervals)==1:return 0
        intervals.sort(key=lambda kv:kv[1])
        y=intervals[0][1]
        ans=0
        for i in range(1,len(intervals)):
            if intervals[i][0]<y:
                ans+=1
            else:
                y=intervals[i][1]
        return ans    

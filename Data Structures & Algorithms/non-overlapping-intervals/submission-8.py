class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda kv:kv[1])
        ans=0
        y=intervals[0][1]
        for i in range(1,len(intervals)):
            if intervals[i][0]<y:
                ans+=1
            else:
                y=intervals[i][1]
        return ans
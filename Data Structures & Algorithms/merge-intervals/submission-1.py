class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals)==1:
            return intervals
        intervals.sort(key=lambda kv:kv[0])
        l1=[]
        x=intervals[0][0]
        y=intervals[0][1]
        flag=0
        for r in range(1,len(intervals)):
            if intervals[r][0]<=y and intervals[r][1]>y:
                y=intervals[r][1]
            elif intervals[r][0]>y:
                l1.append([x,y])
                x=intervals[r][0]
                y=intervals[r][1]
            elif intervals[r][0]<=y and intervals[r][1]<=y:
                continue
        if len(l1)==0 or l1[-1]!=[x,y]:
            l1.append([x,y])
        return l1
            

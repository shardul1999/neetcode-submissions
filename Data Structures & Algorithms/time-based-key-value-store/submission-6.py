class TimeMap:

    def __init__(self):
        self.d={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.d:
            self.d[key].append([timestamp,value])
        else:
            self.d[key]=[[timestamp,value]]
        
    def get(self, key: str, timestamp: int) -> str:
        if key in self.d:
            x=''
            l=0
            r=len(self.d[key])-1
            while l<=r:
                mid=l+(r-l)//2
                if self.d[key][mid][0]==timestamp:
                    return self.d[key][mid][1]
                elif self.d[key][mid][0]<timestamp:
                    x=self.d[key][mid][1]
                    l=mid+1
                else:
                    r=mid-1
            return x
        return ''

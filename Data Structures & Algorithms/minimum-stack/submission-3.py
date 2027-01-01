class MinStack:

    def __init__(self):
        self.l1=[]
        self.mini=[]

    def push(self, val: int) -> None:
        self.l1.append(val)
        if not self.mini or val<=self.mini[-1]:
            self.mini.append(val)

    def pop(self) -> None:
        x=self.l1.pop()
        if self.mini and x==self.mini[-1]:
            self.mini.pop()

    def top(self) -> int:
        return self.l1[-1]

    def getMin(self) -> int:
        return self.mini[-1]
        

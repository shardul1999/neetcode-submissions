import math
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        l=[]
        if len(tokens)==1:return int(tokens[0])
        total=0
        num1=0
        num2=0
        for i in tokens:
            if i in ['+','-','*','/']:
                num1=l[-1]
                l.pop()
                num2=l[-1]
                l.pop()
                if i=='+':
                    total=num1+num2
                elif i=='-':
                    total=num2-num1
                elif i=='*':
                    total=num1*num2
                else:
                    total=num2/num1
                    if total<0:
                        total=math.ceil(total)
                    else:
                        total=math.floor(total)
                l.append(total)
            else:
                l.append(int(i))
        return total

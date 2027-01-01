class Solution:
    def isValid(self, s: str) -> bool:
        l=[]
        if len(s)%2!=0:
            return False
        for i in s:
            print(l)
            if i in ['(','{','[']:
                l.append(i)
            else:
                if len(l)==0:
                    return False
                elif (l[-1]=='[' and i==']') or (l[-1]=='{' and i=='}') or (l[-1]=='(' and i==')'):
                    l.pop()
                else:
                    return False
        if len(l)==0:
            return True
        else:
            return False
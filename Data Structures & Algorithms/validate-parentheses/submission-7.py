class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0: return False
        d={'}':'{',']':'[',')':'('}
        l=[]
        for i in range(len(s)):
            if s[i] in ['}',']',')']:
                if len(l)>0 and l[-1]==d[s[i]]:
                    l.pop()
                else:
                    return False
            else:
                l.append(s[i])
        if len(l)!=0:
            return False
        return True

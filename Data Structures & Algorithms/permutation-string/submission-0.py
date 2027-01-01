class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1=''.join(sorted(s1))
        n=len(s1)
        for i in range(len(s2)-n+2):
            if s1==''.join(sorted(s2[i:i+n])):
                return True
        return False
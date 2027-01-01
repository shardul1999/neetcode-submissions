class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=[]
        for i in s:
            if i.isalnum():
                l.append(i)
        s1="".join(l)
        return s1.lower()==s1.lower()[::-1]
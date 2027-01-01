class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1=''
        for i in s:
            if i.isalnum() is True:
                s1+=i
        print(s1,'\n',s1[::-1])
        if s1.lower()==s1[::-1].lower():
            return True
        else:
            return False
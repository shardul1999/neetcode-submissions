class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s1=[]
        for i in nums:
            if i in s1:
                return True
            else:
                s1.append(i)
        return False
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) in [0,1]:
            return False
        s=set(nums)
        return len(s)!=len(nums)
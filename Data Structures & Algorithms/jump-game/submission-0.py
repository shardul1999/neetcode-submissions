class Solution:
    def canJump(self, nums: List[int]) -> bool:
        x=0
        for i in range(len(nums)):
            if i>x:
                return False
            if (i+nums[i])>x:
                x=(i+nums[i])
        return True
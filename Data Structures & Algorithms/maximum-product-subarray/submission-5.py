class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_max=1
        maxi=-999999
        curr_min=1
        for i in range(len(nums)):
            old_max=curr_max
            curr_max=max(curr_max*nums[i],nums[i],curr_min*nums[i])
            maxi=max(maxi,curr_max)
            curr_min=min(old_max*nums[i],nums[i],curr_min*nums[i])
        return maxi
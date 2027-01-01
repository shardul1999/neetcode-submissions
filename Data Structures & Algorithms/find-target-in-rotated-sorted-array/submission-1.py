class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l=0
        n=len(nums)
        r=n-1
        while l<=r:
            mid=l+(r-l)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]<nums[r]:
                if nums[mid]<target and target<=nums[r]:
                    l=mid+1
                else:
                    r=mid
            else: 
                if nums[mid]>target and target>=nums[l]:
                    r=mid
                else:
                    l=mid+1
        return -1
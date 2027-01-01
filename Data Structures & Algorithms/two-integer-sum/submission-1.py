class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        for i in range(len(nums)):
            if (target-nums[i]) in d:
                return [d[target-nums[i]][0],i]
            elif nums[i] in d:
                d[nums[i]].append(i)
            else:
                d[nums[i]]=[i]
        return [-1,-1]

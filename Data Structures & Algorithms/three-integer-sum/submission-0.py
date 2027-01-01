class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n=len(nums)
        l1=[]
        for i in range(n-2):
            if nums[i]>0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l=i+1
            r=n-1
            while l<r:
                s=nums[i]+nums[l]+nums[r]
                if s<0:
                    l+=1
                elif s>0:
                    r-=1
                else:
                    l1.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
        return l1
        # n=len(nums)
        # d={}
        # l=[]
        # for i in range(n):
        #     d[nums[i]]=i
        #     for j in range(i+1,n):
        #         if (-nums[i]-nums[j]) in d and i!=d[(-nums[i]-nums[j])] and j!=d[(-nums[i]-nums[j])]:
        #             l.append([nums[i],nums[j],-nums[i]-nums[j]])
        #         else:
        #             d[nums[j]]=j
        # return l
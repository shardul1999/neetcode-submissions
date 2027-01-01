class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n=len(nums1)
        m=len(nums2)
        l=0
        r=0
        l1=[]
        while l<n and r<m:
            if nums1[l]<nums2[r]:
                l1.append(nums1[l])
                l+=1
            else:
                l1.append(nums2[r])
                r+=1
        while l<n:
            l1.append(nums1[l])
            l+=1
        while r<m:
            l1.append(nums2[r])
            r+=1
        if (m+n)%2==0:
            return (l1[(m+n)//2]+l1[((m+n)//2)-1])/2
        else:
            return l1[(m+n)//2]







class Solution:
    def trap(self, height: List[int]) -> int:
        l=0
        r=len(height)-1
        l_max=height[l]
        r_max=height[r]
        total=0
        while l<r:
            if height[l]>l_max:
                l_max=height[l]
            if height[r]>r_max:
                r_max=height[r]
            if l_max<r_max:
                total+=l_max-height[l]
                l+=1
            else:
                total+=r_max-height[r]
                r-=1
        return total



        
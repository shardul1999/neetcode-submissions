class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices)==1: return 0
        mini=prices[0]
        maxi=prices[0]
        p=0
        for i in range(1,len(prices)):
            p=max(p,prices[i]-mini)
            mini=min(prices[i],mini)
        return max(0,p)
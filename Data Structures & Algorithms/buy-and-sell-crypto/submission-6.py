class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices)==1: return 0
        mini=prices[0]
        maxi=prices[0]
        p=0
        for i in range(1,len(prices)):
            maxi=prices[i]
            p=max(p,maxi-mini)
            mini=min(prices[i],mini)
            # print(maxi,' ',mini,' ',p)
        return max(0,p)
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit=0
        mini=prices[0]
        for i in range(1,len(prices)):
            mini=min(mini,prices[i])
            maxprofit=max(maxprofit,prices[i]-mini)
        return maxprofit
        
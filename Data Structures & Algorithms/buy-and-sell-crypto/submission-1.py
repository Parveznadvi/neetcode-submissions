class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        left=0
        right=left+1
        profit=0
        while (right<len(prices)):
            if prices[right]>prices[left]:
                profit=max(profit,prices[right]-prices[left])
                right+=1
            elif prices[right]<=prices[left]:
                left=right
                right=left+1
        
        return profit
        
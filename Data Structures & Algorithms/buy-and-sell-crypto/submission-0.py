class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # buy=-1
        # sell = -1
        # profit=0
        # for i in range(0,len(prices)-1):
        #     if  prices[i] < prices[i+1]:
        #         buy = i+1
        #     elif  prices[i] < prices[buy]:
        #         sell = i-1
        # if buy >= 0 and sell >= 0 and buy < sell:
        #     profit = prices[sell]-prices[buy]
        #     return profit

        buy = prices[0]
        profit= 0
        for sell in range(1,len(prices)):
            profit = max(prices[sell]-buy,profit)
            buy = min(buy,prices[sell])
        return profit







        
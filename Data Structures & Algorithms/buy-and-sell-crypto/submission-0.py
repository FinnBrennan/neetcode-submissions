class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        

        most_prof = 0
        buying_price = prices[0]

        for price in prices: 


            if price <= buying_price:
                buying_price = price
            
            if price - buying_price > most_prof:
                most_prof = price-buying_price


        return most_prof




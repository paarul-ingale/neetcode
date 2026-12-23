class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        sum1 = 0
        sum2 = 0
        for i in range(0,k+1):
            sum1 += min(tickets[i],tickets[k])
        for i in range(k+1 , len(tickets)):
            sum2+= min(tickets[i],tickets[k]-1)
        return sum1+sum2

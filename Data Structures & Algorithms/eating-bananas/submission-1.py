class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        temp = 0
        res = 0

        while l<=r:
            k= (l+r)//2
            temp = 0

            for x in piles:
                temp+= math.ceil(float(x) / k)
            if temp<=h:
                res = k
                r = k-1
            else:
                l=k+1

        return res
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        while left < right:
            mid = left + (right - left)//2
            hours = self.getHours(piles, mid)
            if hours > h:
                left = mid + 1
            else:
                right = mid
        return left

    def getHours(self, piles: List[int], rate: int) -> int:
        hours = 0
        for i in piles:
            hours += (i + rate - 1)//rate
        return hours

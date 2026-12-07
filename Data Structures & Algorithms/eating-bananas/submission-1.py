class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if len(piles) > h:
            return -1
        left, right = 1, max(piles)
        ret = 1
        while left <= right:
            mid = left + (right - left)//2
            hours = self.getHoursRequired(mid, piles)
            if hours <= h:
                right = mid - 1
                ret = mid
            else:
                left = mid + 1
        return left

    def getHoursRequired(self, rate: int, piles: List[int]) -> int:
        hours = 0
        for pile in piles:
            hours += (pile + rate - 1)//rate
        return hours


        
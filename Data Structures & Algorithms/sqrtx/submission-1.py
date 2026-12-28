class Solution:
    def mySqrt(self, x: int) -> int:
        left, right = 1, (x + 1)//2
        while left < right:
            mid = left + (right - left + 1) // 2
            val = mid * mid
            if val <= x:
                left = mid
            else:
                right = mid - 1
        return right
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left)//2
            val = nums[mid]
            if val > target:
                right -= 1
            elif val < target:
                left += 1
            else: return mid
        return -1

        
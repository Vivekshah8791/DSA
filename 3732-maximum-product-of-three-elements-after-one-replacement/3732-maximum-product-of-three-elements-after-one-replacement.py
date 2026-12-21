class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs, reverse=True)
        return 100000 * nums[0] * nums[1] if nums[0] * nums[1] >= 0 else -100000 * nums[0] * nums[1]
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        for l in range(len(nums)):
            mini = nums[l]
            maxi = nums[l]
            for r in range(l, len(nums)):
                mini = min(mini, nums[r])
                maxi = max(maxi, nums[r])
                ans += maxi - mini

        return ans
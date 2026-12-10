class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        change={}
        for i in range(len(nums)):
            change[nums[i]]=i
        for u,v in operations:
            pos=change[u]
            del change[u]
            change[v]=pos
        ans=[0]*len(nums)
        for key,val in change.items():
            ans[val]=key
        return ans
            
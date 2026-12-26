class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on={}
        for i in range(len(bulbs)):
            if bulbs[i] in on:
                del on[bulbs[i]]
            else:
                on[bulbs[i]]=i
        print(on)
        ans=[]
        for key,value in on.items():
            ans.append(key)
        ans.sort()
        return ans
        
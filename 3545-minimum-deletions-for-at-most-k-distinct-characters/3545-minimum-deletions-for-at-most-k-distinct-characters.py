class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        n=len(s)
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        arr=[]
        for key,value in freq.items():
            arr.append([value,key])
        arr.sort(key=lambda x:x[0],reverse=True)
        diff=len(arr)-k
        ans=0
        for i in range(diff):
            value,key=arr.pop()
            ans+=value
        return ans
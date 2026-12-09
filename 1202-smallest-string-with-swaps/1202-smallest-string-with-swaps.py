class DisjointSetUnion:
    def __init__(self,n):
        self.parent=[i for i in range(n)]
        self.size=[1 for _ in range(n)]
    def find(self,x):
        if x==self.parent[x]:
            return x
        self.parent[x]=self.find(self.parent[x])
        return self.parent[x]
    def union(self,u,v):
        pu=self.find(u)
        pv=self.find(v)
        if pu==pv:
            return 
        if self.size[pu]>self.size[pv]:
            self.parent[pv]=pu
            self.size[pu]+=self.size[pv]
        elif self.size[pu]<self.size[pv]:
            self.parent[pu]=pv
            self.size[pv]+=self.size[pu]
        else:
            self.parent[pu]=pv
            self.size[pv]+=self.size[pu]

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        d=DisjointSetUnion(len(s))
        for u,v in pairs:
            d.union(u,v)
        groups = defaultdict(list)

        for i in range(len(s)):
            root = d.find(i)
            groups[root].append(i)
        ans=list(s)
        for key,value in groups.items():
            indices=sorted(value)
            chars=sorted(s[i] for i in indices)
            for i in range(len(indices)):
                ans[indices[i]]=chars[i]
        return "".join(ans)
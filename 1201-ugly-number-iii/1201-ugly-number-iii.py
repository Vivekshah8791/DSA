class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab=math.lcm(a,b)
        ac=math.lcm(a,c)
        bc=math.lcm(b,c)
        abc=math.lcm(a,b,c)
        low=1
        high=min(a,b,c)*n
        while low<high:
            mid=low+(high-low)//2
            count=mid//a+mid//b+mid//c-mid//ab-mid//ac-mid//bc+mid//abc
            if count>=n:
                high=mid
            else:
                low=mid+1
        return low

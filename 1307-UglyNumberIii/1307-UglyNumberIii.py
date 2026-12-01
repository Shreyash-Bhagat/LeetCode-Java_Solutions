# Last updated: 1/12/2026, 11:15:32 am
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x,y):
            return math.lcm(x,y)

        ab = lcm(a,b)
        bc = lcm(b,c)
        ac = lcm(a,c)
        abc = lcm(ab,c)

        def count_ugly(x):
            return(
                (x//a)+(x//b)+(x//c)
                -(x//ab)-(x//bc)-(x//ac)+
                (x//abc)
            )
        low,high=1,n*min(a,b,c)
        while low < high:
            mid = low+(high-low)//2
            if(count_ugly(mid)>=n):
                high=mid
            else:
                low=mid+1
        return low

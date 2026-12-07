# Last updated: 7/12/2026, 8:25:28 pm
class Solution:
    def minimumBuckets(self, ham: str) -> int:
        z = list(ham)
        n = len(z)
        ans = 0
        i = 0
        while i< len(z):
            if z[i] != 'H':
                i+=1
                continue
            if i+1 < n and z[i+1] == '.':
                ans+=1
                i+=2
            elif i > 0 and z[i-1] == '.':
                ans+=1
            else:
                return -1
            i+=1
        return ans

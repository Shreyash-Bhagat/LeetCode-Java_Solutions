# Last updated: 22/12/2026, 9:24:33 am
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        z = [0]*26
        for i in s:
            z[(ord(i)-97)]+=1
        print(z)

        for i in range(k):
            maxx = max(z)
            z.remove(maxx)
        
        ans = 0
        for i in range(len(z)):
            if(z[i]!=0):
                ans+=z[i]
        return ans 


# Last updated: 4/12/2026, 6:09:20 pm
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        z = list(s)
        st = 0
        ed = len(s)-1
        while(st<=ed):
            if(z[st] == z[ed]):
                return st
            else:
                st+=1
                ed-=1
        return -1
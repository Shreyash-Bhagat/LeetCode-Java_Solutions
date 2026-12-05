# Last updated: 5/12/2026, 12:51:58 pm
class Solution:
    def resultingString(self, s: str) -> str:
        z = []
        for i in s:
            if(len(z)>0 and (abs(ord(z[-1])-ord(i))==1 or abs(ord(z[-1])-ord(i))==25)):
                z.pop()
            else:
                z.append(i)
        return "".join(z)
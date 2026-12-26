# Last updated: 26/12/2026, 3:54:45 pm
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        z = [0]*100
        for i in range(len(bulbs)):
            z[bulbs[i]-1] +=1
        ans = []
        for i in range(len(z)):
            if(z[i]%2 != 0):
                ans.append(i+1)
        return ans

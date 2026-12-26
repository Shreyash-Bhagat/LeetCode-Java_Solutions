# Last updated: 26/12/2026, 3:58:48 pm
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # z = [0]*100
        # for i in range(len(bulbs)):
        #     z[bulbs[i]-1] +=1
        ans = []
        # for i in range(len(z)):
        #     if(z[i]%2 != 0):
        #         ans.append(i+1)

        z = set(bulbs)
        for i in z:
            if(bulbs.count(i) % 2 != 0):
                ans.append(i)
        return sorted(ans)

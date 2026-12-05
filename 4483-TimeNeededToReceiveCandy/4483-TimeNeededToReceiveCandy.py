# Last updated: 5/12/2026, 9:05:16 pm
class Solution:
    def candyDistribution(self, na: int, nc: int) -> int:
        candy = 12
        time = 0
        nc+=1
        if(nc<=8):
            return 0
        while(nc >0):
            tna = min(na,candy,4)
            na-=tna
            candy-=tna

            tnc = min(nc,candy,8)
            nc -= tnc
            candy -= tnc
            print(candy) 
            
            if(candy>0 and nc>0):
                tt = min(nc,candy)
                nc-=tt
                candy-=tt
            if(nc == 0):
                return time
            if(nc > 0):
                candy+=12 
                time+=5
                
        return time
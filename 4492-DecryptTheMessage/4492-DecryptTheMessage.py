# Last updated: 5/12/2026, 10:36:49 pm
class Solution:
    def decryptMessage(self, s: str) -> str:
        z = s.split(" ")
        ans = []
        alpha = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        for i in z:
            l = i.split("#")
            num = int(l[1])
            str = list(l[0])
            # print(str)
            add = num%26
            # print(add)
            st = ''
            for i in str:
                a = (ord(i)-97-add)%26
                st+=alpha[a]
            ans.append(st)
            # print(ans)
        return " ".join(ans)
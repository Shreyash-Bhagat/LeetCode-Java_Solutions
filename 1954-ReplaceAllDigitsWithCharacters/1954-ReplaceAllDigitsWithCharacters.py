# Last updated: 13/12/2026, 11:33:24 am
class Solution:
    def replaceDigits(self, s: str) -> str:
        stt = ""
        for i in range(len(s)):
            if(i%2!=0):
                z = ord(s[i-1])+int(s[i])
                stt+=(chr(z))
            else:
                stt+=(s[i])

        return stt

# Last updated: 19/12/2026, 2:43:43 pm
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        j = ""
        indx = 0
        while(len(j) < len(s) and indx < len(words)):
            j+=words[indx]
            if(j==s):
                return True
            indx+=1
        return j==s
        
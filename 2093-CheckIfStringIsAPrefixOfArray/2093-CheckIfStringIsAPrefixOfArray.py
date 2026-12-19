# Last updated: 19/12/2026, 2:42:25 pm
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        j = ""
        indx = 0
        while(len(j) < len(s) and indx < len(words)):
            j+=words[indx]
            indx+=1
        return j==s
        
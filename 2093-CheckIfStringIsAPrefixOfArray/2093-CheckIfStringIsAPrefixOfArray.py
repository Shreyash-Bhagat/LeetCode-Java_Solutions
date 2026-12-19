# Last updated: 19/12/2026, 2:38:10 pm
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        j = ""
        indx = 0
        while(len(j) < len(s) and indx < len(words)):
            j+=words[indx]
            indx+=1
        # print(j)
        return j==s
        
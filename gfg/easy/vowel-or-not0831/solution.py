class Solution:
    def isVowel(self, ch: str) -> bool:
        # code here
        if ch.lower() in "aeiou":
            return True
        else :
            return False
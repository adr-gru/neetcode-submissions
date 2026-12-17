class Solution:
    def isPalindrome(self, s: str) -> bool:
        pal = ""
        for char in s:
            if char.isalnum():
                pal = pal + char
        pal = pal.lower()
        reverseStr = ""
        for char in pal:
            reverseStr = char + reverseStr
        print(pal) 
        return reverseStr == pal
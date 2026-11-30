class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleanedStr = ""
        for char in s:
            if char.isalnum() and char != " ":
                cleanedStr+= char
        print(cleanedStr)
        return cleanedStr[::-1].lower() == cleanedStr.lower()
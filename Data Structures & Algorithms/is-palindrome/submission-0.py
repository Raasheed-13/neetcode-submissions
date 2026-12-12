class Solution:
    def isPalindrome(self, s: str) -> bool:
        a=''
        for i in s:
            # print(i)
            if i.isalnum():
                a+=i.lower()
        return a[::-1]==a
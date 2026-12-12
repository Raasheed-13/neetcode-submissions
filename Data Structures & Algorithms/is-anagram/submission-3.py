class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        cs={}
        for i in s:
            cs[i]=cs.get(i,0)+1
        for i in t:
            if i not in cs or cs[i]==0:
                return False
            cs[i]-=1
        return True 
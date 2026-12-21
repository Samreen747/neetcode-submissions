class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1=[]
        t1=[]
        for i in s:
            s1.append(i)
        for j in t:
            t1.append(j)

        s1.sort()
        t1.sort()
        if s1 == t1:
            return True
        else:
            return False
        
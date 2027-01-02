class Solution:
    def secondHighest(self, s: str) -> int:
        ans=[]
        for i in s:
            if i.isdigit():
                ans.append(i)
        ans=list(set(ans))
        ans.sort()
        if len(ans)<2:
            return -1
        else:
            return int(ans[-2])
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        n = len(s)
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i] = 1

        l = len(d)
        if k>=l:
            return 0
        else:
            if all(val==1 for val in d.values()):
                return n-k
            else:
                ans = 0
                while l!=k:
                    min_key = min(d,key=d.get)
                    ans += d[min_key]
                    d.pop(min_key)
                    l = len(d)

                return ans
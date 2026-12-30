class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dis_lst = []
        for i in arr:
            if arr.count(i) == 1:
                dis_lst.append(i)

        if len(dis_lst) < k:
            return ""
        else:
            return dis_lst[k-1]
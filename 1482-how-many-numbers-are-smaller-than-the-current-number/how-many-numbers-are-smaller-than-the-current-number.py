class Solution:
    def smallerNumbersThanCurrent(self, a: list[int]) -> list[int]:
        ans=[]
        for i in range(len(a)):
            count=0
            for j in range(len(a)):
                if (a[i]>a[j]):
                    count+=1
            ans.append(count)
        return ans   
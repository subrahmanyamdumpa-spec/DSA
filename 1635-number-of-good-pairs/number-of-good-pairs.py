class Solution:
    def numIdenticalPairs(self, a: list[int]) -> int:
        count=0
        for i in range(len(a)):
            for j in range(i+1,len(a)):
                if(a[i]==a[j]):
                    count+=1
        return count
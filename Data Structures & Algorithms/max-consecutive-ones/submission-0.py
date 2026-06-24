class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        j=0
        diff=0
        for i in range(0,len(nums)):
            if nums[i] == 1 and len(nums)-1!=i:
                j+=1 
            elif len(nums)-1==i and nums[i]== 1:
                if diff<=j:
                   diff=j+1
            else:
                if diff<=j:
                   diff=j
                j=0
        return diff
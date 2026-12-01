class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n=len(nums)
        freq=dict()
        for i in range(len(nums)):
            freq[nums[i]]=freq.get(nums[i],0)+1
            if freq[nums[i]]>n//2:
                return nums[i]

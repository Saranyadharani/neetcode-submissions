class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map=dict()
        for i,num in enumerate(nums):
            complementary=target-num
            if complementary in map:
                return [map[complementary],i]
            map[num]=i
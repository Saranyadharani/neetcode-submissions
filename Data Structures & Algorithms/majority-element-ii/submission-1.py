class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        map={}
        result=[]
        n=len(nums)
        for num in nums:
            map[num]=map.get(num,0)+1
            if map[num]>n//3 and num not in result:
                result.append(num)
        return result
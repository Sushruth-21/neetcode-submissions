class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = Counter(nums)
        max_value = max(n.values())
        tk =  [k for k,v in n.items() if v == max_value]
        return tk[0]